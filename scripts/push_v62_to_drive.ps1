# 1-Click Google Drive v6.2 Backup Sync (run when gdrive token server is online)
# Uses official gdrive CLI namespaces: readonly / mutate
$ErrorActionPreference = "Continue"
$rootId = "1YVX2G291NCDqMeKA_2_yF6KErM5hxZzY"
$skillsDir = "D:\Skills md design\01_SYSTEM_SKILLS"

Write-Host "=== 1. List 00_FACELESS_AGENCY_MASTER ==="
gdrive readonly ls $rootId --max 50

Write-Host "=== 2. Check if 01_SYSTEM_SKILLS exists ==="
gdrive readonly search --name-contains "01_SYSTEM_SKILLS" --parent-id $rootId

Write-Host "=== 3. Check pending System_Backup_Mirror diff plan ==="
python "D:\Niche_Factory_Studio\scripts\sync_cloud_backup.py" --status
Write-Host "Create folder with: gdrive mutate mkdir `"01_SYSTEM_SKILLS`" --parent $rootId"
Write-Host "Upload each file from $skillsDir with: gdrive mutate upload <file> --parent <folder_id>"
