# 1-Click Cloud Sync Script: Top 5 v6.4 -> Master Google Sheet + 5 Multi-Tab Google Docs + Drive Status
$ErrorActionPreference = "Continue"
$sid = "1CqRSfgjJKZuFkxsX_T6JqCGEDPTIrqm1heZFNgjbUbI"
$batchFile = "D:\Niche_Factory_Studio\config\top5_v64_sheet_batch.json"

Write-Host "=== 1. UPDATE MASTER GOOGLE SHEET (batch write + changelog append) ==="
gsheets mutate batch $sid $batchFile
gsheets mutate append $sid "'04_Global_Changelog'!A:E" "2026-12-26,v6.4,Top 5 (CH_009/010/011/012/014),Yarnhub CH_012 fixed from fake Unreal 3D to realistic overcast 1940s WWII doc (Sat 62.9 / 32+ DB); all 5 rebuilt at full v6.3 depth (25/25 JSONs pass); Breakdown + Prompting + Video Editor studios synced; sanitizer & backup leak fixed.,Antigravity"

Write-Host "`n=== 2. SYNC 5 MULTI-TAB GOOGLE DOCS (check live info) ==="
$docs = @(
    @{ slug="grim_history_2d";        id="1LdONNCvPhe2wDfOpTfh1G2N3EyepOa2FbKD1wSzqvSk" },
    @{ slug="lost_motors_archive";    id="1yAwe88cjbvsQkFOYIrVy_QLM_RjqiuE4FmYUzIeJbOA" },
    @{ slug="imaginary_survival_pov"; id="1CzYVwi-S9lfvwraFhFpG3koNrn6bq47OQPp5F18g8z8" },
    @{ slug="iron_chronicle_3d";      id="1I4TbneN3RQt-Y_-9QGEDtPU8DvBdjE6Qr_aqB5i_zZ8" },
    @{ slug="pov_science_explores";   id="1w3Z-amNQ1ZKmPYXF-PcbWGW5NEv7TiUFv_veEEOss8Y" }
)
foreach ($d in $docs) {
    $dir = "D:\Niche_Factory_Studio\niches\$($d.slug)"
    Write-Host "Doc $($d.slug) ($($d.id)) ready from $dir"
    gdocs readonly info $d.id | Select-Object -First 6
}

Write-Host "`n=== 3. DRIVE BACKUP PLAN STATUS (cleaned: ~280 tracked files) ==="
python "D:\Niche_Factory_Studio\scripts\sync_cloud_backup.py" --status
