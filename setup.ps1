$ErrorActionPreference = "Stop"

if (-not (Test-Path ".venv")) {
    $version = & python -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')"
    $usePythonLauncher = $LASTEXITCODE -ne 0
    if (-not $usePythonLauncher) {
        try {
            $parsedVersion = [version]$version
            $usePythonLauncher = $parsedVersion -lt [version]"3.11" -or $parsedVersion -ge [version]"4.0"
        }
        catch {
            $usePythonLauncher = $true
        }
    }
    if ($usePythonLauncher) {
        $foundVersion = $null
        foreach ($candidate in @("3.14", "3.13", "3.12", "3.11")) {
            & py "-$candidate" -c "import sys" 2>$null
            if ($LASTEXITCODE -eq 0) {
                $foundVersion = $candidate
                break
            }
        }
        if (-not $foundVersion) {
            throw "Install Python 3.11 or newer (3.x), then rerun setup."
        }
        & py "-$foundVersion" -m venv .venv
    }
    else {
        & python -m venv .venv
    }
    if ($LASTEXITCODE -ne 0) {
        throw "Failed to create the virtual environment."
    }
}

$python = Join-Path (Get-Location) ".venv\Scripts\python.exe"
if (-not (Test-Path $python)) {
    $python = Join-Path (Get-Location) ".venv\bin\python.exe"
}
if (-not (Test-Path $python)) {
    throw "Could not locate the virtual environment's Python executable."
}
$version = & $python -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')"
if ($LASTEXITCODE -ne 0 -or [version]$version -lt [version]"3.11" -or [version]$version -ge [version]"4.0") {
    throw "The existing .venv must use Python 3.11+ (3.x). Replace it, then rerun setup."
}
& $python -m pip install --upgrade pip
if ($LASTEXITCODE -ne 0) {
    throw "Failed to upgrade pip in the virtual environment."
}
& $python -m pip install -r requirements.txt
if ($LASTEXITCODE -ne 0) {
    throw "Dependency installation failed."
}

if (-not (Test-Path ".env")) {
    Copy-Item ".env.example" ".env"
    Write-Host "Created .env. Add GEMINI_API_KEY if you plan to use Gemini."
}

Write-Host "Setup complete. Start the app with: $python -m streamlit run app.py"
