$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath $PSScriptRoot
if (-not (Test-Path -LiteralPath '.venv\Scripts\python.exe')) {
    $sightlineRuntime = Join-Path $env:USERPROFILE '.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe'
    if (Test-Path -LiteralPath $sightlineRuntime) {
        & $sightlineRuntime -m venv .venv
    } else {
        py -3.12 -m venv .venv
    }
    if ($LASTEXITCODE -ne 0) { throw 'Python 3.12 is required.' }
}
& '.\.venv\Scripts\python.exe' -m pip install torch==2.8.0 torchvision==0.23.0 --index-url https://download.pytorch.org/whl/cpu
if ($LASTEXITCODE -ne 0) { throw 'PyTorch installation failed.' }
& '.\.venv\Scripts\python.exe' -m pip install -r requirements.txt --no-build-isolation --timeout 120
if ($LASTEXITCODE -ne 0) { throw 'Dependency installation failed.' }
& '.\.venv\Scripts\python.exe' scripts\download_detector.py
if ($LASTEXITCODE -ne 0) { throw 'NanoDet download failed; check your network and try again.' }
& '.\.venv\Scripts\python.exe' scripts\download_incidents.py
if ($LASTEXITCODE -ne 0) { throw 'Pose model download failed; check your network and try again.' }
& '.\.venv\Scripts\python.exe' scripts\download_speech.py
if ($LASTEXITCODE -ne 0) { throw 'Speech model download failed; check your network and try again.' }
& '.\.venv\Scripts\python.exe' scripts\download_model.py
if ($LASTEXITCODE -ne 0) { throw 'Model download failed; check your network and try again.' }
& '.\.venv\Scripts\python.exe' scripts\download_translation.py
if ($LASTEXITCODE -ne 0) { throw 'Korean translation model download failed; check your network and try again.' }
& '.\.venv\Scripts\python.exe' scripts\download_llm.py
if ($LASTEXITCODE -ne 0) { throw 'Function-call LLM base model download failed; check your network and try again.' }
Write-Host 'Ready. Double-click start.cmd.'
