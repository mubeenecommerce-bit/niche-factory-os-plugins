# Permanent Cloud-First Push Engine (v6.5) — Google Docs FIRST, Retry-Safe on Token Timeouts!
# Usage:
#   powershell -ExecutionPolicy Bypass -File D:\Niche_Factory_Studio\scripts\push_cloud_first.ps1 -Channel iron_chronicle_3d
#   powershell -ExecutionPolicy Bypass -File D:\Niche_Factory_Studio\scripts\push_cloud_first.ps1 -AllActive
param(
    [string]$Channel = "",
    [switch]$AllActive
)
$ErrorActionPreference = "Continue"

function Run-WithRetry {
    param([string]$Exe, [string[]]$CmdArgs)
    for ($try = 1; $try -le 6; $try++) {
        $out = & $Exe @CmdArgs 2>&1
        if ($LASTEXITCODE -eq 0) { return @{ ok = $true; out = ($out -join "`n") } }
        $msg = ($out -join " ")
        if ($msg -match "context deadline exceeded|temporarily unavailable|EOF|reset") {
            Start-Sleep -Seconds 2
            continue
        }
        return @{ ok = $false; out = $msg }
    }
    return @{ ok = $false; out = "Max retries exceeded" }
}

if ($AllActive) {
    $prep = python "D:\Niche_Factory_Studio\scripts\cloud_first_sync.py" --all-active
} elseif ($Channel) {
    $prep = python "D:\Niche_Factory_Studio\scripts\cloud_first_sync.py" --channel $Channel
} else {
    Write-Host "Specify -Channel <slug> or -AllActive"
    exit 2
}

$manifest = Get-Content "D:\Niche_Factory_Studio\config\cloud_plain_staging\manifest.json" -Raw | ConvertFrom-Json
$ok = 0; $fail = 0
foreach ($ch in $manifest) {
    Write-Host "=== PUSHING $($ch.channel_id) $($ch.slug) -> $($ch.doc_id) ==="
    foreach ($t in $ch.tabs) {
        $res = Run-WithRetry "gdocs" @("mutate","write",$ch.doc_id,"--file",$t.plain_path,"--clear","--tab",$t.tab_id)
        if ($res.ok) { $ok++; Write-Host "  [OK] $($t.label) ($($t.tab_id), $($t.words)w)" }
        else { $fail++; Write-Host "  [FAIL] $($t.label): $($res.out)" }
        Start-Sleep -Seconds 1
    }
}
Write-Host "=== DONE: $ok / $($ok + $fail) tabs pushed live ==="
