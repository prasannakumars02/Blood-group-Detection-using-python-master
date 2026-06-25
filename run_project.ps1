Param(
    [ValidateSet("demo","gui")]
    [string]$mode = "demo"
)

# Create venv if missing
if (-not (Test-Path -Path .venv)) {
    Write-Host "Creating virtual environment .venv..."
    python -m venv .venv
}

$py = Join-Path -Path (Resolve-Path .venv) -ChildPath "Scripts\python.exe"

# Upgrade pip and install requirements
& $py -m pip install --upgrade pip
& $py -m pip install -r requirements.txt

switch ($mode) {
    "demo" {
        Write-Host "Running demo.py..."
        & $py demo.py
        break
    }
    "gui" {
        Write-Host "Running GUI.py..."
        & $py GUI.py
        break
    }
}
