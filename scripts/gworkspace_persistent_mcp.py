"""
Persistent Global Google Workspace MCP Server (Drive + Sheets + Docs)
---------------------------------------------------------------------
Independent of Antigravity plugin/login email switches!
Stores user-owned OAuth token.json (or service_account.json) locally in:
  C:\\Users\\user\\.gemini\\google_workspace_persistent\\

Supported Auth Modes (priority order):
  1. service_account.json -> Never expires; share target Drive folders/Sheets/Docs
                             with the service account's client_email.
  2. token.json (+ client_secret.json) -> Desktop OAuth 2.0 with offline refresh_token.
                             Set OAuth Consent Screen to "In Production" in Google Cloud
                             so the refresh token never expires after 7 days.

CLI Modes:
  python gworkspace_persistent_mcp.py              -> Run stdio MCP server (default)
  python gworkspace_persistent_mcp.py --status     -> Show auth status (zero secrets printed)
  python gworkspace_persistent_mcp.py --auth       -> Run 1-time browser OAuth login & save token.json
  python gworkspace_persistent_mcp.py --self-test  -> Verify imports, tool registry & config
"""

from __future__ import annotations

import argparse
import io
import json
import mimetypes
import os
import sys
from pathlib import Path
from typing import Any

from google.auth.transport.requests import Request
from google.oauth2 import service_account
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from googleapiclient.http import MediaFileUpload, MediaIoBaseDownload
from mcp.server.mcpserver import MCPServer

SCOPES = [
    "https://www.googleapis.com/auth/drive",
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/documents",
]

DEFAULT_AUTH_DIR = Path(r"C:\Users\user\.gemini\google_workspace_persistent")
AUTH_DIR = Path(os.environ.get("GWORKSPACE_AUTH_DIR", str(DEFAULT_AUTH_DIR)))
CLIENT_SECRET_PATH = AUTH_DIR / "client_secret.json"
TOKEN_PATH = AUTH_DIR / "token.json"
SERVICE_ACCOUNT_PATH = AUTH_DIR / "service_account.json"

GOOGLE_EXPORT_MIMES = {
    ".pdf": "application/pdf",
    ".txt": "text/plain",
    ".md": "text/markdown",
    ".csv": "text/csv",
    ".xlsx": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    ".docx": "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    ".pptx": "application/vnd.openxmlformats-officedocument.presentationml.presentation",
}

DEFAULT_EXPORT_BY_GOOGLE_MIME = {
    "application/vnd.google-apps.document": ("text/plain", ".txt"),
    "application/vnd.google-apps.spreadsheet": ("text/csv", ".csv"),
    "application/vnd.google-apps.presentation": ("application/pdf", ".pdf"),
}

mcp = MCPServer(
    name="google-workspace-persistent",
    instructions=(
        "Permanent global Google Drive, Sheets, and Docs MCP server using locally "
        "stored user-owned credentials so switching Antigravity login emails never "
        "disconnects Workspace access."
    ),
)


def _ensure_auth_dir() -> None:
    AUTH_DIR.mkdir(parents=True, exist_ok=True)


def _save_token_atomic(creds: Credentials) -> None:
    _ensure_auth_dir()
    tmp_path = TOKEN_PATH.with_suffix(".json.tmp")
    tmp_path.write_text(creds.to_json(), encoding="utf-8")
    tmp_path.replace(TOKEN_PATH)


def _load_credentials() -> tuple[Any, str]:
    """Load persistent credentials without ever prompting inside MCP stdio mode."""
    if SERVICE_ACCOUNT_PATH.exists():
        creds = service_account.Credentials.from_service_account_file(
            str(SERVICE_ACCOUNT_PATH), scopes=SCOPES
        )
        return creds, "service_account"

    if TOKEN_PATH.exists():
        creds = Credentials.from_authorized_user_file(str(TOKEN_PATH), SCOPES)
        if creds and creds.valid:
            return creds, "oauth_token"
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
            _save_token_atomic(creds)
            return creds, "oauth_token_refreshed"
        raise RuntimeError(
            "Saved token.json is expired/invalid and has no valid refresh_token. "
            "Run auth_once.cmd (or `python gworkspace_persistent_mcp.py --auth`) once."
        )

    if CLIENT_SECRET_PATH.exists():
        raise RuntimeError(
            "client_secret.json found, but token.json is not created yet. "
            "Double-click C:\\Users\\user\\.gemini\\google_workspace_persistent\\auth_once.cmd "
            "(or run `python D:\\Niche_Factory_Studio\\scripts\\gworkspace_persistent_mcp.py --auth`)."
        )

    raise RuntimeError(
        "No credentials found in "
        f"{AUTH_DIR}. Place either `client_secret.json` (Desktop OAuth) and run auth_once.cmd, "
        "OR place `service_account.json` (never-expiring key shared to your Drive/Sheet)."
    )


def _get_service(api: str, version: str):
    creds, _ = _load_credentials()
    return build(api, version, credentials=creds, cache_discovery=False)


def _get_auth_status_dict() -> dict[str, Any]:
    _ensure_auth_dir()
    info: dict[str, Any] = {
        "auth_dir": str(AUTH_DIR),
        "service_account_present": SERVICE_ACCOUNT_PATH.exists(),
        "client_secret_present": CLIENT_SECRET_PATH.exists(),
        "token_present": TOKEN_PATH.exists(),
        "ready": False,
        "mode": "unconfigured",
        "account_email": None,
        "token_expiry_utc": None,
        "has_refresh_token": None,
        "next_step": "",
    }

    try:
        if SERVICE_ACCOUNT_PATH.exists():
            raw = json.loads(SERVICE_ACCOUNT_PATH.read_text(encoding="utf-8"))
            info["mode"] = "service_account"
            info["account_email"] = raw.get("client_email")
            info["ready"] = True
            info["warning"] = (
                "Option B (Service Account) has 0 GB personal storage quota — creating new Docs/ZIPs "
                "on a personal @gmail.com Drive can fail with 403 storageQuotaExceeded. "
                "Option A (Personal Gmail OAuth via client_secret.json + token.json) is strongly recommended."
            )
            info["next_step"] = (
                "Prefer Option A (OAuth) for personal Gmail Drive create/upload. If keeping Service Account, "
                f"share target Drive/Sheet with {info['account_email']}."
            )
            return info

        if TOKEN_PATH.exists():
            creds = Credentials.from_authorized_user_file(str(TOKEN_PATH), SCOPES)
            info["mode"] = "oauth_token"
            info["has_refresh_token"] = bool(creds.refresh_token)
            info["token_expiry_utc"] = creds.expiry.isoformat() if creds.expiry else None
            info["scopes"] = list(creds.scopes or SCOPES)
            if creds.expired and creds.refresh_token:
                creds.refresh(Request())
                _save_token_atomic(creds)
                info["token_expiry_utc"] = creds.expiry.isoformat() if creds.expiry else None
            if creds.valid:
                info["ready"] = True
                try:
                    drive = build("drive", "v3", credentials=creds, cache_discovery=False)
                    about = drive.about().get(fields="user(emailAddress,displayName)").execute()
                    info["account_email"] = about.get("user", {}).get("emailAddress")
                except Exception as exc:
                    info["account_lookup_warning"] = str(exc)
                info["permanence_lock"] = {
                    "independent_of_antigravity_email": True,
                    "atomic_refresh_token_save": True,
                    "full_scopes": all(s in (creds.scopes or SCOPES) for s in SCOPES),
                }
                info["next_step"] = "Ready! Persistent Option A login active across Antigravity email switches."
                return info
            info["next_step"] = (
                "token.json expired without valid refresh token. Re-run auth_once.cmd."
            )
            return info

        if CLIENT_SECRET_PATH.exists():
            try:
                raw_cs = json.loads(CLIENT_SECRET_PATH.read_text(encoding="utf-8"))
                cs_key = "installed" if "installed" in raw_cs else next(iter(raw_cs.keys()), "")
                info["oauth_client_type"] = cs_key
                info["oauth_project_id"] = raw_cs.get(cs_key, {}).get("project_id")
            except Exception:
                pass
            info["mode"] = "awaiting_one_time_auth"
            info["next_step"] = (
                f"Verify project '{info.get('oauth_project_id') or 'your project'}' has Drive/Sheets/Docs APIs enabled "
                f"and OAuth consent published 'In Production', then double-click `{AUTH_DIR / 'auth_once.cmd'}` once."
            )
            return info

        info["next_step"] = (
            f"Drop `client_secret.json` (Desktop OAuth, published 'In Production') OR "
            f"`service_account.json` into `{AUTH_DIR}`. See README_SETUP_ROMAN_URDU.txt."
        )
        return info
    except Exception as exc:
        info["error"] = str(exc)
        info["next_step"] = "Check credential file validity or re-run auth_once.cmd."
        return info


def _err(exc: Exception) -> str:
    if isinstance(exc, HttpError):
        return f"Google API error ({exc.resp.status}): {exc._get_reason()}"
    return f"Error: {exc}"


# ---------------------------------------------------------------------------
# MCP Tools
# ---------------------------------------------------------------------------

@mcp.tool()
def workspace_auth_status() -> str:
    """Check persistent Google Drive/Sheets/Docs authentication status (no secrets returned)."""
    return json.dumps(_get_auth_status_dict(), indent=2, ensure_ascii=False)


@mcp.tool()
def drive_search(query: str, page_size: int = 20) -> str:
    """Search Google Drive files/folders. Accepts Drive query syntax or a plain filename."""
    try:
        drive = _get_service("drive", "v3")
        q = query.strip()
        is_drive_syntax = any(
            op in q for op in ("=", " contains ", " in parents", "trashed", "has ")
        )
        if q and not is_drive_syntax:
            escaped = q.replace("'", "\\'")
            q = f"name contains '{escaped}' and trashed = false"
        elif q and "trashed" not in q:
            q = f"({q}) and trashed = false"
        res = drive.files().list(
            q=q or "trashed = false",
            pageSize=max(1, min(page_size, 100)),
            fields="files(id, name, mimeType, modifiedTime, size, parents, webViewLink)",
            supportsAllDrives=True,
            includeItemsFromAllDrives=True,
        ).execute()
        return json.dumps(res.get("files", []), indent=2, ensure_ascii=False)
    except Exception as exc:
        return _err(exc)


@mcp.tool()
def drive_list(folder_id: str = "root", page_size: int = 50) -> str:
    """List files and subfolders inside a Google Drive folder."""
    try:
        drive = _get_service("drive", "v3")
        fid = (folder_id or "root").replace("'", "\\'")
        res = drive.files().list(
            q=f"'{fid}' in parents and trashed = false",
            pageSize=max(1, min(page_size, 100)),
            orderBy="folder,name",
            fields="files(id, name, mimeType, modifiedTime, size, webViewLink)",
            supportsAllDrives=True,
            includeItemsFromAllDrives=True,
        ).execute()
        return json.dumps(res.get("files", []), indent=2, ensure_ascii=False)
    except Exception as exc:
        return _err(exc)


@mcp.tool()
def drive_upload_or_update(
    local_path: str,
    name: str = "",
    parent_folder_id: str = "",
    existing_file_id: str = "",
    mime_type: str = "",
) -> str:
    """Upload a local file to Drive, or update an existing Drive file ID in-place."""
    try:
        src = Path(local_path)
        if not src.exists() or not src.is_file():
            return f"Error: Local file not found: {src}"
        detected_mime = mime_type or mimetypes.guess_type(str(src))[0] or "application/octet-stream"
        media = MediaFileUpload(str(src), mimetype=detected_mime, resumable=True)
        drive = _get_service("drive", "v3")

        if existing_file_id.strip():
            meta: dict[str, Any] = {}
            if name.strip():
                meta["name"] = name.strip()
            updated = drive.files().update(
                fileId=existing_file_id.strip(),
                body=meta,
                media_body=media,
                fields="id, name, mimeType, modifiedTime, size, webViewLink",
                supportsAllDrives=True,
            ).execute()
            return json.dumps({"action": "updated_in_place", "file": updated}, indent=2)

        body: dict[str, Any] = {"name": name.strip() or src.name}
        if parent_folder_id.strip():
            body["parents"] = [parent_folder_id.strip()]
        created = drive.files().create(
            body=body,
            media_body=media,
            fields="id, name, mimeType, modifiedTime, size, webViewLink",
            supportsAllDrives=True,
        ).execute()
        return json.dumps({"action": "created", "file": created}, indent=2)
    except Exception as exc:
        return _err(exc)


@mcp.tool()
def drive_download(file_id: str, output_path: str) -> str:
    """Download a Drive file (auto-exports Google Docs/Sheets/Slides based on extension)."""
    try:
        drive = _get_service("drive", "v3")
        meta = drive.files().get(
            fileId=file_id.strip(),
            fields="id, name, mimeType",
            supportsAllDrives=True,
        ).execute()
        g_mime = meta.get("mimeType", "")
        dest = Path(output_path)
        dest.parent.mkdir(parents=True, exist_ok=True)

        if g_mime.startswith("application/vnd.google-apps."):
            ext = dest.suffix.lower()
            export_mime = GOOGLE_EXPORT_MIMES.get(ext)
            if not export_mime:
                export_mime, default_ext = DEFAULT_EXPORT_BY_GOOGLE_MIME.get(
                    g_mime, ("application/pdf", ".pdf")
                )
                if not dest.suffix:
                    dest = dest.with_suffix(default_ext)
            req = drive.files().export_media(fileId=file_id.strip(), mimeType=export_mime)
        else:
            req = drive.files().get_media(fileId=file_id.strip(), supportsAllDrives=True)

        fh = io.FileIO(str(dest), "wb")
        downloader = MediaIoBaseDownload(fh, req)
        done = False
        while not done:
            _, done = downloader.next_chunk()
        fh.close()
        return json.dumps(
            {
                "status": "downloaded",
                "file_id": file_id.strip(),
                "name": meta.get("name"),
                "output_path": str(dest),
                "bytes": dest.stat().st_size,
            },
            indent=2,
        )
    except Exception as exc:
        return _err(exc)


@mcp.tool()
def sheets_list_tabs(spreadsheet_id: str) -> str:
    """List all tabs in a Google Spreadsheet (title, sheetId, rowCount, columnCount)."""
    try:
        sheets = _get_service("sheets", "v4")
        res = sheets.spreadsheets().get(
            spreadsheetId=spreadsheet_id.strip(),
            fields="properties.title,sheets.properties(sheetId,title,index,gridProperties)",
        ).execute()
        out = {
            "title": res.get("properties", {}).get("title"),
            "tabs": [s.get("properties", {}) for s in res.get("sheets", [])],
        }
        return json.dumps(out, indent=2, ensure_ascii=False)
    except Exception as exc:
        return _err(exc)


@mcp.tool()
def sheets_read(spreadsheet_id: str, range_a1: str) -> str:
    """Read values from a Google Sheet range (e.g. `'04_Global_Changelog'!A1:H20`)."""
    try:
        sheets = _get_service("sheets", "v4")
        res = sheets.spreadsheets().values().get(
            spreadsheetId=spreadsheet_id.strip(),
            range=range_a1,
        ).execute()
        return json.dumps(
            {"range": res.get("range"), "values": res.get("values", [])},
            indent=2,
            ensure_ascii=False,
        )
    except Exception as exc:
        return _err(exc)


@mcp.tool()
def sheets_append(spreadsheet_id: str, range_a1: str, rows: list[list[Any]]) -> str:
    """Append rows to a Google Sheet tab using USER_ENTERED formatting."""
    try:
        sheets = _get_service("sheets", "v4")
        res = sheets.spreadsheets().values().append(
            spreadsheetId=spreadsheet_id.strip(),
            range=range_a1,
            valueInputOption="USER_ENTERED",
            insertDataOption="INSERT_ROWS",
            body={"values": rows},
        ).execute()
        return json.dumps(res.get("updates", res), indent=2, ensure_ascii=False)
    except Exception as exc:
        return _err(exc)


@mcp.tool()
def sheets_write(spreadsheet_id: str, range_a1: str, rows: list[list[Any]]) -> str:
    """Write/overwrite values in a Google Sheet range using USER_ENTERED formatting."""
    try:
        sheets = _get_service("sheets", "v4")
        res = sheets.spreadsheets().values().update(
            spreadsheetId=spreadsheet_id.strip(),
            range=range_a1,
            valueInputOption="USER_ENTERED",
            body={"values": rows},
        ).execute()
        return json.dumps(res, indent=2, ensure_ascii=False)
    except Exception as exc:
        return _err(exc)


def _extract_doc_text(content: list[dict[str, Any]]) -> str:
    parts: list[str] = []
    for elem in content or []:
        para = elem.get("paragraph")
        if para:
            for pe in para.get("elements", []):
                tr = pe.get("textRun")
                if tr and "content" in tr:
                    parts.append(tr["content"])
        table = elem.get("table")
        if table:
            for row in table.get("tableRows", []):
                cells = []
                for cell in row.get("tableCells", []):
                    cells.append(_extract_doc_text(cell.get("content", [])).strip())
                parts.append(" | ".join(cells) + "\n")
    return "".join(parts)


def _find_tab_body(doc: dict[str, Any], tab_id: str) -> tuple[dict[str, Any], str]:
    tabs = doc.get("tabs") or []
    if not tabs:
        return doc.get("body", {}), ""
    if tab_id.strip():
        target = tab_id.strip()
        for t in tabs:
            props = t.get("tabProperties", {})
            if props.get("tabId") == target:
                return t.get("documentTab", {}).get("body", {}), target
        raise ValueError(f"Tab ID '{target}' not found in document.")
    first = tabs[0]
    first_id = first.get("tabProperties", {}).get("tabId", "")
    return first.get("documentTab", {}).get("body", {}), first_id


@mcp.tool()
def docs_read(document_id: str, tab_id: str = "") -> str:
    """Read text content of a Google Doc (or a specific tab ID in a multi-tab Doc)."""
    try:
        docs = _get_service("docs", "v1")
        doc = docs.documents().get(
            documentId=document_id.strip(), includeTabsContent=True
        ).execute()
        body, resolved_tab = _find_tab_body(doc, tab_id)
        tabs_meta = [
            {
                "tabId": t.get("tabProperties", {}).get("tabId"),
                "title": t.get("tabProperties", {}).get("title"),
            }
            for t in (doc.get("tabs") or [])
        ]
        return json.dumps(
            {
                "title": doc.get("title"),
                "tab_id": resolved_tab or None,
                "tabs": tabs_meta,
                "text": _extract_doc_text(body.get("content", [])),
            },
            indent=2,
            ensure_ascii=False,
        )
    except Exception as exc:
        return _err(exc)


@mcp.tool()
def docs_append(document_id: str, text: str, tab_id: str = "") -> str:
    """Append plain text to the end of a Google Doc (or specific tab ID)."""
    try:
        docs = _get_service("docs", "v1")
        doc = docs.documents().get(
            documentId=document_id.strip(), includeTabsContent=True
        ).execute()
        body, resolved_tab = _find_tab_body(doc, tab_id)
        content = body.get("content", [])
        end_index = max(1, (content[-1].get("endIndex", 2) - 1) if content else 1)
        loc: dict[str, Any] = {"index": end_index}
        if resolved_tab:
            loc["tabId"] = resolved_tab
        docs.documents().batchUpdate(
            documentId=document_id.strip(),
            body={"requests": [{"insertText": {"location": loc, "text": text}}]},
        ).execute()
        return json.dumps(
            {
                "status": "appended",
                "document_id": document_id.strip(),
                "tab_id": resolved_tab or None,
                "chars": len(text),
            },
            indent=2,
        )
    except Exception as exc:
        return _err(exc)


@mcp.tool()
def docs_replace_tab_text(document_id: str, text: str, tab_id: str = "") -> str:
    """Clear and replace the entire plain text inside a Google Doc tab without touching other tabs."""
    try:
        docs = _get_service("docs", "v1")
        doc = docs.documents().get(
            documentId=document_id.strip(), includeTabsContent=True
        ).execute()
        body, resolved_tab = _find_tab_body(doc, tab_id)
        content = body.get("content", [])
        end_index = (content[-1].get("endIndex", 1) - 1) if content else 1
        requests: list[dict[str, Any]] = []
        if end_index > 1:
            rng: dict[str, Any] = {"startIndex": 1, "endIndex": end_index}
            if resolved_tab:
                rng["tabId"] = resolved_tab
            requests.append({"deleteContentRange": {"range": rng}})
        loc: dict[str, Any] = {"index": 1}
        if resolved_tab:
            loc["tabId"] = resolved_tab
        requests.append({"insertText": {"location": loc, "text": text}})
        docs.documents().batchUpdate(
            documentId=document_id.strip(),
            body={"requests": requests},
        ).execute()
        return json.dumps(
            {
                "status": "replaced",
                "document_id": document_id.strip(),
                "tab_id": resolved_tab or None,
                "chars": len(text),
            },
            indent=2,
        )
    except Exception as exc:
        return _err(exc)


# ---------------------------------------------------------------------------
# CLI Entrypoints
# ---------------------------------------------------------------------------

def _run_interactive_auth() -> int:
    _ensure_auth_dir()
    if SERVICE_ACCOUNT_PATH.exists():
        print("service_account.json already exists! No browser login needed.")
        print(json.dumps(_get_auth_status_dict(), indent=2))
        return 0
    if not CLIENT_SECRET_PATH.exists():
        print(
            f"[ERROR] Missing {CLIENT_SECRET_PATH}\n"
            f"Please download your Desktop OAuth JSON from Google Cloud Console and save it as:\n"
            f"  {CLIENT_SECRET_PATH}\n"
            f"Then run auth_once.cmd again.\n"
            f"Guide: {AUTH_DIR / 'README_SETUP_ROMAN_URDU.txt'}"
        )
        return 1

    print("Opening browser for 1-time Google Workspace login (offline refresh_token)...")
    flow = InstalledAppFlow.from_client_secrets_file(str(CLIENT_SECRET_PATH), SCOPES)
    creds = flow.run_local_server(
        port=0,
        access_type="offline",
        prompt="consent",
        include_granted_scopes="true",
    )
    _save_token_atomic(creds)
    print(f"[SUCCESS] Persistent token saved to: {TOKEN_PATH}")
    print(json.dumps(_get_auth_status_dict(), indent=2, ensure_ascii=False))
    return 0


def _run_self_test() -> int:
    tool_mgr = getattr(mcp, "_tool_manager", None)
    tools = list(tool_mgr.list_tools()) if tool_mgr and hasattr(tool_mgr, "list_tools") else []
    report = {
        "python": sys.executable,
        "mcp_server_name": mcp.name,
        "tool_count": len(tools),
        "tools": [t.name for t in tools],
        "auth_status": _get_auth_status_dict(),
    }
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0 if len(tools) >= 10 else 1


def main() -> int:
    parser = argparse.ArgumentParser(description="Persistent Global Google Workspace MCP Server")
    parser.add_argument("--status", action="store_true", help="Show persistent auth status")
    parser.add_argument("--auth", action="store_true", help="Run 1-time OAuth browser login")
    parser.add_argument("--self-test", action="store_true", help="Verify tool registry & setup")
    args = parser.parse_args()

    if args.status:
        print(json.dumps(_get_auth_status_dict(), indent=2, ensure_ascii=False))
        return 0
    if args.auth:
        return _run_interactive_auth()
    if args.self_test:
        return _run_self_test()

    mcp.run(transport="stdio")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
