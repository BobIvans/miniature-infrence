$ErrorActionPreference = "Stop"

$RepoRoot = (Resolve-Path (Join-Path $PSScriptRoot "../..")).Path
Push-Location $RepoRoot
$SttProcess = $null
try {
    $LocalPython = Join-Path $RepoRoot ".venv/Scripts/python.exe"
    if (-not (Test-Path $LocalPython)) {
        throw "Create the project venv first; expected .venv\Scripts\python.exe."
    }
    $Python = (Resolve-Path $LocalPython).Path
    $CacheDir = Join-Path $RepoRoot "artifacts/laya-desk"
    New-Item -ItemType Directory -Force -Path $CacheDir | Out-Null
    $Stdout = Join-Path $CacheDir "local-stt.stdout.log"
    $Stderr = Join-Path $CacheDir "local-stt.stderr.log"

    & $Python -c "import faster_whisper, pyaudiowpatch" 2>$null
    if ($LASTEXITCODE -ne 0) {
        throw "Install local dependencies first: & '$Python' -m pip install faster-whisper PyAudioWPatch"
    }

    $SttProcess = Start-Process -FilePath $Python -WorkingDirectory $RepoRoot -PassThru -WindowStyle Minimized `
        -ArgumentList @("-m", "inference_factory.laya.stt_server", "--host", "127.0.0.1", "--port", "8001", "--model", "base", "--device", "cpu", "--compute-type", "int8") `
        -RedirectStandardOutput $Stdout -RedirectStandardError $Stderr

    $Ready = $false
    for ($i = 0; $i -lt 300; $i++) {
        if ($SttProcess.HasExited) {
            throw "Local STT exited during startup. Inspect $Stderr"
        }
        try {
            $Health = Invoke-RestMethod -Uri "http://127.0.0.1:8001/health" -TimeoutSec 2
            if ($Health.status -eq "ready") { $Ready = $true; break }
        } catch {
            Start-Sleep -Seconds 1
        }
    }
    if (-not $Ready) {
        throw "Local STT did not become ready within 300 seconds. Inspect $Stderr"
    }

    $env:LAYA_STT_URL = "http://127.0.0.1:8001/v1/audio/transcriptions"
    $env:LAYA_STT_MODEL = "base"
    Write-Host "Local STT is ready. Starting Laya Desk on http://127.0.0.1:8765/"
    & (Join-Path $RepoRoot "tools/laya_desk/start-laya-desk.ps1")
}
finally {
    if ($SttProcess -and -not $SttProcess.HasExited) {
        Stop-Process -Id $SttProcess.Id -Force
    }
    Pop-Location
}
