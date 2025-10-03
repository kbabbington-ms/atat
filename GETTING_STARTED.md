# 🚀 Getting Started Checklist

Use this checklist to ensure you have everything set up correctly.

## ☑️ Prerequisites

- [ ] **Python 3.11 or higher** installed
  ```powershell
  python --version  # Should show 3.11.x or higher
  ```

- [ ] **Git** installed
  ```powershell
  git --version
  ```

- [ ] **Azure CLI** installed (optional but recommended)
  ```powershell
  az --version
  ```

- [ ] **Azure Account** with access to subscriptions
  - At least "Reader" role for inventory
  - "Contributor" role if you want to delete resources

## ☑️ Initial Setup

- [ ] **Clone the repository**
  ```powershell
  git clone <your-repo-url>
  cd Tenant_Audit
  ```

- [ ] **Run the setup script**
  ```powershell
  .\setup.ps1
  ```
  This will:
  - Create a virtual environment
  - Install all dependencies
  - Create a `.env` file from template

- [ ] **Configure Azure credentials** in `.env` file
  
  **Option A: Service Principal (Recommended for automation)**
  ```env
  AZURE_TENANT_ID=your-tenant-id
  AZURE_CLIENT_ID=your-client-id
  AZURE_CLIENT_SECRET=your-client-secret
  ```
  
  **Option B: Azure CLI (Easy for local development)**
  ```powershell
  az login
  # Leave credentials blank in .env
  ```

## ☑️ Verify Installation

- [ ] **Check Python packages**
  ```powershell
  .\venv\Scripts\Activate.ps1
  pip list | Select-String "fastapi|azure"
  ```

- [ ] **Test Azure authentication**
  ```powershell
  python -c "from app.services.azure_auth import AzureAuthService; service = AzureAuthService(); print(service.test_authentication())"
  ```

## ☑️ First Run

- [ ] **Start the application**
  ```powershell
  .\venv\Scripts\Activate.ps1
  python -m app.main
  ```
  
- [ ] **Open your browser**
  - Navigate to: http://localhost:8000
  - You should see the Azure Tenant Audit dashboard

- [ ] **Check authentication status**
  - Look for green "Authentication successful" banner
  - If red, check your Azure credentials

## ☑️ Basic Functionality Tests

- [ ] **View Dashboard**
  - Click "Dashboard" in navigation
  - Should show subscription count and charts

- [ ] **View Subscriptions**
  - Click "Subscriptions" in navigation
  - Should list all your Azure subscriptions
  - Note: If empty, verify Azure credentials

- [ ] **View Resources**
  - Click "Resources" in navigation
  - Should list resources across subscriptions
  - Try filtering by resource type

- [ ] **View Advisor Recommendations**
  - Click "Advisor" in navigation
  - Should show cost, performance, security recommendations

- [ ] **View Defender Recommendations**
  - Click "Defender" in navigation
  - Should show security findings

- [ ] **Test Export**
  - In Resources section, click "Export JSON"
  - File should download successfully

## ☑️ Optional: Development Setup

- [ ] **Install development dependencies**
  ```powershell
  pip install -r requirements-dev.txt
  ```

- [ ] **Run tests**
  ```powershell
  pytest tests/ -v
  ```

- [ ] **Run linting**
  ```powershell
  flake8 app/
  black app/ --check
  mypy app/
  ```

- [ ] **Configure IDE**
  - Set Python interpreter to `.\venv\Scripts\python.exe`
  - Install recommended extensions (Python, Pylance, etc.)

## ☑️ Optional: Docker Setup

- [ ] **Install Docker Desktop**
  - Download from: https://www.docker.com/products/docker-desktop

- [ ] **Build Docker image**
  ```powershell
  docker build -t azure-tenant-audit -f docker/Dockerfile .
  ```

- [ ] **Run Docker container**
  ```powershell
  docker run -p 8000:8000 --env-file .env azure-tenant-audit
  ```

- [ ] **Or use Docker Compose**
  ```powershell
  cd docker
  docker-compose up
  ```

## ☑️ Optional: GitHub Setup (for contributors)

- [ ] **Fork the repository** on GitHub

- [ ] **Clone your fork**
  ```powershell
  git clone https://github.com/your-username/Tenant_Audit.git
  ```

- [ ] **Add upstream remote**
  ```powershell
  git remote add upstream https://github.com/original-owner/Tenant_Audit.git
  ```

- [ ] **Create feature branch**
  ```powershell
  git checkout -b feature/your-feature-name
  ```

## ☑️ Optional: CI/CD Setup (for maintainers)

- [ ] **Configure GitHub Secrets**
  - Go to: Settings → Secrets and variables → Actions
  - Add the following secrets:
    - `AZURE_TENANT_ID`
    - `AZURE_CLIENT_ID`
    - `AZURE_CLIENT_SECRET`
    - `AZURE_WEBAPP_PUBLISH_PROFILE` (for Azure deployment)
    - `DOCKER_USERNAME` (for Docker Hub)
    - `DOCKER_PASSWORD` (for Docker Hub)

- [ ] **Verify CI pipeline**
  - Push a commit to trigger GitHub Actions
  - Check that all workflows pass

## 🎯 Quick Command Reference

### Local Development
```powershell
# Activate virtual environment
.\venv\Scripts\Activate.ps1

# Run application
python -m app.main

# Run with auto-reload
uvicorn app.main:app --reload

# Run tests
pytest tests/ -v

# Run tests with coverage
pytest tests/ --cov=app --cov-report=html

# Format code
black app/ tests/

# Lint code
flake8 app/ tests/

# Type checking
mypy app/
```

### Docker
```powershell
# Build image
docker build -t azure-tenant-audit -f docker/Dockerfile .

# Run container
docker run -p 8000:8000 --env-file .env azure-tenant-audit

# Using docker-compose
cd docker
docker-compose up
docker-compose down
```

### Azure CLI
```powershell
# Login
az login

# List subscriptions
az account list --output table

# Create service principal
az ad sp create-for-rbac --name "sp-tenant-audit" --role "Reader"
```

## ❓ Troubleshooting

### Issue: Import errors after setup
**Solution**: Ensure virtual environment is activated
```powershell
.\venv\Scripts\Activate.ps1
```

### Issue: Authentication failed
**Solution**: Check Azure credentials
```powershell
# Test Azure CLI authentication
az account show

# Or verify .env file has correct values
```

### Issue: No subscriptions found
**Solution**: Verify Azure permissions
```powershell
az role assignment list --assignee your-email@domain.com
```

### Issue: Port 8000 already in use
**Solution**: Use a different port
```powershell
uvicorn app.main:app --port 8080
```

### Issue: Module not found errors
**Solution**: Reinstall dependencies
```powershell
pip install -r requirements.txt --force-reinstall
```

## 📚 Next Steps

Once everything is checked off:

1. **Read the documentation**
   - [ ] [README.md](README.md) - Full project overview
   - [ ] [Quick Start Guide](docs/quickstart.md) - Detailed setup guide
   - [ ] [Deployment Guide](docs/deployment.md) - Production deployment

2. **Explore the application**
   - [ ] Try all sections (Dashboard, Subscriptions, Resources, etc.)
   - [ ] Test filtering and search features
   - [ ] Export data for analysis

3. **Learn more**
   - [ ] [API Documentation](http://localhost:8000/api/docs) - Interactive API docs
   - [ ] [Contributing Guide](CONTRIBUTING.md) - How to contribute
   - [ ] [Security Policy](SECURITY.md) - Security best practices

## ✅ Success Indicators

You're ready to go when:
- ✅ Application starts without errors
- ✅ Authentication banner is green
- ✅ Dashboard shows your subscriptions
- ✅ Resources load successfully
- ✅ Export functions work
- ✅ All tests pass (if running locally)

## 🆘 Need Help?

- 📖 Check the [Quick Start Guide](docs/quickstart.md)
- 🐛 Open an [issue](https://github.com/your-repo/issues)
- 💬 Start a [discussion](https://github.com/your-repo/discussions)
- 📧 Contact maintainers (for security issues)

---

**Happy Auditing! 🎉**

Last updated: 2024-01-XX
