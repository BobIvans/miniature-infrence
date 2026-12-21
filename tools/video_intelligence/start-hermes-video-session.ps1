[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string]$HandoffPath
)

$ErrorActionPreference = "Stop"
$Resolved = (Resolve-Path -LiteralPath $HandoffPath).Path
if (-not (Test-Path -LiteralPath $Resolved -PathType Leaf)) {
    throw "Handoff markdown file not found. Run the local OBS ingest first."
}

Write-Host "Krypton Hermes video handoff: $Resolved"
Get-Content -LiteralPath $Resolved -Raw | Write-Host
Write-Warning "Hermes video_analyze sends the full video to its configured multimodal provider. This may incur charges and transfer private screen contents off this PC."
$Consent = Read-Host "Type CONFIRM HERMES VIDEO PROVIDER UPLOAD only after checking provider, data policy and price"
if ($Consent -cne "CONFIRM HERMES VIDEO PROVIDER UPLOAD") {
    Write-Host "Cancelled. Hermes was not launched and no file was uploaded."
    exit 2
}

& hermes tools enable video
if ($LASTEXITCODE -ne 0) { throw "Could not enable Hermes video toolset." }
& hermes chat --toolsets video
if ($LASTEXITCODE -ne 0) { throw "Hermes exited with code $LASTEXITCODE" }
