$ErrorActionPreference = "Stop"

$RepoRoot = (Resolve-Path (Join-Path $PSScriptRoot "../..")).Path
Push-Location $RepoRoot
try {
    $LocalPython = Join-Path $RepoRoot ".venv/Scripts/python.exe"
    if (Test-Path $LocalPython) {
        $Python = $LocalPython
    } elseif (Get-Command py -ErrorAction SilentlyContinue) {
        $Python = "py"
    } elseif (Get-Command python -ErrorAction SilentlyContinue) {
        $Python = "python"
    } else {
        throw "Python 3 is not installed or not on PATH."
    }

    $Sha = (& git rev-parse HEAD).Trim()
    if ($LASTEXITCODE -ne 0 -or $Sha.Length -notin @(40, 64)) {
        throw "Cannot resolve the exact repository HEAD SHA."
    }

    $CacheDir = Join-Path $RepoRoot "artifacts/laya-desk"
    New-Item -ItemType Directory -Force -Path $CacheDir | Out-Null
    $Catalog = Join-Path $CacheDir "functions-$Sha.json"

    & $Python -m inference_factory.cli.main functions build --repo-root $RepoRoot --repo-sha $Sha --out $Catalog
    if ($LASTEXITCODE -ne 0) {
        throw "Function catalog build failed; Laya Desk was not started."
    }

    $Arguments = @(
        "-m", "inference_factory.laya.desk",
        "--repo-root", $RepoRoot,
        "--repo-sha", $Sha,
        "--catalog", $Catalog,
        "--db", (Join-Path $CacheDir "laya-desk.sqlite3"),
        "--ui-root", (Join-Path $RepoRoot "tools/laya_desk"),
        "--host", "127.0.0.1",
        "--port", "8765",
        "--open-browser"
    )

    if ($env:LAYA_INFERENCE_URL) {
        $Arguments += @("--inference-url", $env:LAYA_INFERENCE_URL)
        if ($env:LAYA_INFERENCE_MODEL) {
            $Arguments += @("--inference-model", $env:LAYA_INFERENCE_MODEL)
        }
    }

    if ($env:LAYA_STT_URL) {
        $Arguments += @("--stt-url", $env:LAYA_STT_URL)
        if ($env:LAYA_STT_MODEL) {
            $Arguments += @("--stt-model", $env:LAYA_STT_MODEL)
        }
    }

    if ($env:LAYA_MEDIA_LANGUAGE) {
        if ($env:LAYA_MEDIA_LANGUAGE -notin @("auto", "en", "ru", "lv")) {
            throw "LAYA_MEDIA_LANGUAGE must be auto, en, ru or lv."
        }
        $Arguments += @("--media-language", $env:LAYA_MEDIA_LANGUAGE)
    }

    if ($env:LAYA_FFMPEG_EXE) {
        $Arguments += @("--ffmpeg", $env:LAYA_FFMPEG_EXE)
    }

    if ($env:LAYA_ALLOW_SUBMIT -eq "1") {
        $Arguments += "--allow-submit"
        Write-Warning "Queue submission is enabled. It still does not start a worker or GPU."
    } else {
        Write-Host "Laya Desk starts in read-only/dry-run mode. Set LAYA_ALLOW_SUBMIT=1 only after reviewing the workflow."
    }

    Write-Host "Repository SHA: $Sha"
    Write-Host "Chrome URL: http://127.0.0.1:8765/"
    & $Python @Arguments
    if ($LASTEXITCODE -ne 0) {
        throw "Laya Desk exited with code $LASTEXITCODE."
    }
}
finally {
    Pop-Location
}
