# Azure Tenant Audit & Cleanup Tool

A comprehensive web-based application for auditing and managing Azure resources across multiple subscriptions with integrated Azure Advisor and Microsoft Defender recommendations.

## 🚀 Features

- 🔍 **Tenant Inventory** - Complete visibility of all subscriptions and resources
- 💡 **Azure Advisor Integration** - Cost, performance, security, and operational excellence recommendations
- 🛡️ **Microsoft Defender Integration** - Security recommendations and alerts
- 🗑️ **Resource Management** - Safe deletion of individual resources or entire resource groups
- 📊 **Reporting** - Export audit data in JSON, CSV, and Excel formats
- ✅ **Best Practices Validation** - Naming conventions, tagging, and security posture checks
- 📈 **Visual Dashboards** - Interactive charts and statistics

## 🛠️ Technology Stack

- **Backend**: Python 3.11+ with FastAPI
- **Frontend**: HTML5, CSS3, JavaScript (Bootstrap 5)
- **Azure SDK**: azure-identity, azure-mgmt-* packages
- **Authentication**: Azure Active Directory (Entra ID)
- **Deployment**: Docker, Azure App Service
- **CI/CD**: GitHub Actions

## 📋 Prerequisites

- Python 3.11 or higher
- Azure subscription with appropriate permissions:
  - Reader role (minimum) for inventory
  - Contributor role for resource deletion
- Azure CLI (for local development)
- Git

## 🚀 Quick Start

### 1. Clone the Repository

```bash
git clone <repository-url>
cd Tenant_Audit
```

### 2. Set Up Virtual Environment

```powershell
# Windows PowerShell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Copy `.env.example` to `.env` and configure:

```bash
cp .env.example .env
```

Edit `.env` with your Azure credentials:
```env
AZURE_TENANT_ID=your-tenant-id
AZURE_CLIENT_ID=your-client-id
AZURE_CLIENT_SECRET=your-client-secret
```

**Note**: For local development, you can use Azure CLI authentication instead of service principal credentials.

### 4. Run the Application

```bash
uvicorn app.main:app --reload
```

Access the application at: `http://localhost:8000`

## 📁 Project Structure

```
Tenant_Audit/
├── app/
│   ├── __init__.py
│   ├── main.py                    # FastAPI application entry point
│   ├── config.py                  # Configuration management
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── inventory.py           # Resource inventory endpoints
│   │   ├── advisor.py             # Azure Advisor endpoints
│   │   ├── defender.py            # Defender endpoints
│   │   └── cleanup.py             # Resource deletion endpoints
│   ├── services/
│   │   ├── __init__.py
│   │   ├── azure_auth.py          # Azure authentication
│   │   ├── azure_inventory.py     # Resource inventory service
│   │   ├── azure_advisor.py       # Advisor integration
│   │   ├── azure_defender.py      # Defender integration
│   │   └── azure_cleanup.py       # Resource cleanup service
│   ├── models/
│   │   ├── __init__.py
│   │   └── schemas.py             # Pydantic models
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css
│   │   └── js/
│   │       └── main.js
│   └── templates/
│       └── index.html             # Main UI template
├── tests/
│   ├── __init__.py
│   ├── test_auth.py
│   ├── test_inventory.py
│   └── test_cleanup.py
├── docs/
│   ├── deployment.md
│   ├── architecture.md
│   └── api.md
├── .github/
│   └── workflows/
│       ├── ci.yml                 # CI pipeline
│       └── cd.yml                 # CD pipeline
├── docker/
│   └── Dockerfile
├── .gitignore
├── .env.example
├── requirements.txt
├── requirements-dev.txt
└── README.md
```

## 🧪 Development

### Running Tests

```bash
pytest tests/ -v --cov=app
```

### Code Quality

```bash
# Linting
flake8 app/

# Formatting
black app/

# Type checking
mypy app/

# Security scanning
bandit -r app/
```

### Pre-commit Hooks

```bash
pip install pre-commit
pre-commit install
```

## 🐳 Docker Deployment

### Build Image

```bash
docker build -t azure-tenant-audit:latest -f docker/Dockerfile .
```

### Run Container

```bash
docker run -p 8000:8000 --env-file .env azure-tenant-audit:latest
```

## ☁️ Azure Deployment

### Deploy to Azure App Service

```bash
az webapp up --name <app-name> --resource-group <rg-name> --runtime "PYTHON:3.11"
```

See [deployment documentation](docs/deployment.md) for detailed instructions.

## 🔒 Security

- Never commit `.env` files or secrets to version control
- Use Azure Key Vault for production secrets
- Follow principle of least privilege for Azure permissions
- Enable audit logging for all deletion operations
- Review security recommendations regularly

## 🤝 Contributing

1. Create a feature branch: `git checkout -b feature/your-feature`
2. Make your changes and commit: `git commit -am 'Add new feature'`
3. Push to branch: `git push origin feature/your-feature`
4. Submit a Pull Request

## 📝 License

MIT License - See [LICENSE](LICENSE) for details

## 📞 Support

For issues and questions, please open a GitHub issue.

## 🗺️ Roadmap

- [ ] Cost analysis integration
- [ ] Automated cleanup recommendations
- [ ] Scheduled audits
- [ ] Email notifications
- [ ] Azure Policy integration
- [ ] Multi-tenant support
- [ ] Resource tagging automation

## 👥 Authors

- Your Team

## 🙏 Acknowledgments

- Azure SDK for Python team
- FastAPI framework
- Bootstrap UI framework
