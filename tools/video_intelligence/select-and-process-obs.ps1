[CmdletBinding()]
param(
    [string]$Python = "python",
    [string]$OutputRoot = "artifacts/krypton-video-intelligence",
    [string]$KnowledgeDb = "artifacts/laya-desk/knowledge.sqlite3",
    [string]$AsrUrl = $env:KRYPTON_LOCAL_ASR_URL,
    [string]$VisionUrl = $env:KRYPTON_LOCAL_VISION_URL,
    [string]$VisionModel = $env:KRYPTON_LOCAL_VISION_MODEL
)

$ErrorActionPreference = "Stop"
Add-Type -AssemblyName System.Windows.Forms
$Dialog = New-Object System.Windows.Forms.OpenFileDialog
$Dialog.Title = "Выберите одну OBS-запись для локальной обработки Krypton"
$Dialog.Filter = "Видео OBS (*.mp4;*.mkv;*.mov;*.webm;*.avi;*.m4v)|*.mp4;*.mkv;*.mov;*.webm;*.avi;*.m4v|Все файлы (*.*)|*.*"
$Dialog.Multiselect = $false
$Dialog.CheckFileExists = $true

if ($Dialog.ShowDialog() -ne [System.Windows.Forms.DialogResult]::OK) {
    Write-Host "Отменено. Файлы не сканировались и не обрабатывались."
    exit 2
}

$RepoRoot = (Resolve-Path (Join-Path $PSScriptRoot "../..")).Path
$Worker = Join-Path $PSScriptRoot "worker.py"
$Selected = $Dialog.FileName
$CliArgs = @($Worker, "ingest", "--input", $Selected, "--output-root", $OutputRoot, "--db", $KnowledgeDb)
if ($AsrUrl) { $CliArgs += @("--asr-url", $AsrUrl) }
if ($VisionUrl) {
    if (-not $VisionModel) { throw "Set KRYPTON_LOCAL_VISION_MODEL when KRYPTON_LOCAL_VISION_URL is configured." }
    $CliArgs += @("--vision-url", $VisionUrl, "--vision-model", $VisionModel)
}

Push-Location $RepoRoot
try {
    & $Python @CliArgs
    if ($LASTEXITCODE -ne 0) { throw "Video Intelligence failed with exit code $LASTEXITCODE" }
}
finally {
    Pop-Location
}
