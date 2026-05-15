$ErrorActionPreference = "Stop"

if (Test-Path ".venv") {
  try {
    .\.venv\Scripts\python.exe --version | Out-Null
  } catch {
    Write-Host "Existing virtual environment is unavailable. Recreating .venv..."
    Remove-Item -Recurse -Force ".venv"
  }
}

if (-not (Test-Path ".venv")) {
  python -m venv .venv
}

.\.venv\Scripts\python.exe -m pip install -r requirements.txt

Write-Host "Starting campus secondhand system at http://127.0.0.1:5000"
.\.venv\Scripts\python.exe app.py
