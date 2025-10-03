# Azure Tenant Audit & Cleanup Tool - Setup Script
# Run this script to set up the application

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Azure Tenant Audit & Cleanup Tool" -ForegroundColor Cyan
Write-Host "Setup Script" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check Python version
Write-Host "[1/6] Checking Python version..." -ForegroundColor Yellow
$pythonVersion = python --version 2>&1
if ($LASTEXITCODE -eq 0) {
    Write-Host "✓ Python found: $pythonVersion" -ForegroundColor Green
    
    # Check if Python 3.11+
    if ($pythonVersion -match "Python 3\.([0-9]+)\.") {
        $minorVersion = [int]$matches[1]
        if ($minorVersion -lt 11) {
            Write-Host "✗ Python 3.11 or higher required. Found: $pythonVersion" -ForegroundColor Red
            exit 1
        }
    }
} else {
    Write-Host "✗ Python not found. Please install Python 3.11 or higher." -ForegroundColor Red
    exit 1
}

# Create virtual environment
Write-Host ""
Write-Host "[2/6] Creating virtual environment..." -ForegroundColor Yellow
if (Test-Path "venv") {
    Write-Host "Virtual environment already exists." -ForegroundColor Gray
} else {
    python -m venv venv
    if ($LASTEXITCODE -eq 0) {
        Write-Host "✓ Virtual environment created" -ForegroundColor Green
    } else {
        Write-Host "✗ Failed to create virtual environment" -ForegroundColor Red
        exit 1
    }
}

# Activate virtual environment
Write-Host ""
Write-Host "[3/6] Activating virtual environment..." -ForegroundColor Yellow
& .\venv\Scripts\Activate.ps1
if ($LASTEXITCODE -eq 0 -or $env:VIRTUAL_ENV) {
    Write-Host "✓ Virtual environment activated" -ForegroundColor Green
} else {
    Write-Host "Warning: Could not activate virtual environment automatically" -ForegroundColor Yellow
    Write-Host "Please run: .\venv\Scripts\Activate.ps1" -ForegroundColor Yellow
}

# Install dependencies
Write-Host ""
Write-Host "[4/6] Installing dependencies..." -ForegroundColor Yellow
python -m pip install --upgrade pip --quiet
pip install -r requirements.txt --quiet
if ($LASTEXITCODE -eq 0) {
    Write-Host "✓ Dependencies installed" -ForegroundColor Green
} else {
    Write-Host "✗ Failed to install dependencies" -ForegroundColor Red
    exit 1
}

# Install development dependencies
Write-Host ""
Write-Host "[5/6] Installing development dependencies..." -ForegroundColor Yellow
pip install -r requirements-dev.txt --quiet
if ($LASTEXITCODE -eq 0) {
    Write-Host "✓ Development dependencies installed" -ForegroundColor Green
} else {
    Write-Host "Warning: Failed to install development dependencies" -ForegroundColor Yellow
}

# Set up environment file
Write-Host ""
Write-Host "[6/6] Setting up environment configuration..." -ForegroundColor Yellow
if (Test-Path ".env") {
    Write-Host ".env file already exists. Skipping." -ForegroundColor Gray
} else {
    Copy-Item ".env.example" ".env"
    Write-Host "✓ Created .env file from template" -ForegroundColor Green
    Write-Host ""
    Write-Host "⚠ IMPORTANT: Edit .env file with your Azure credentials!" -ForegroundColor Yellow
    Write-Host "   Required variables:" -ForegroundColor Gray
    Write-Host "   - AZURE_TENANT_ID" -ForegroundColor Gray
    Write-Host "   - AZURE_CLIENT_ID" -ForegroundColor Gray
    Write-Host "   - AZURE_CLIENT_SECRET" -ForegroundColor Gray
}

# Summary
Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Setup Complete!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Next steps:" -ForegroundColor White
Write-Host "1. Configure Azure credentials in .env file" -ForegroundColor Gray
Write-Host "2. Run the application:" -ForegroundColor Gray
Write-Host "   python -m app.main" -ForegroundColor Cyan
Write-Host "   or" -ForegroundColor Gray
Write-Host "   uvicorn app.main:app --reload" -ForegroundColor Cyan
Write-Host ""
Write-Host "3. Open your browser to:" -ForegroundColor Gray
Write-Host "   http://localhost:8000" -ForegroundColor Cyan
Write-Host ""
Write-Host "For testing, run:" -ForegroundColor Gray
Write-Host "   pytest tests/" -ForegroundColor Cyan
Write-Host ""
Write-Host "For documentation:" -ForegroundColor Gray
Write-Host "   See README.md and docs/ folder" -ForegroundColor Cyan
Write-Host ""
Write-Host "Happy auditing! 🚀" -ForegroundColor Green
