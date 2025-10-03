# Quick Start Guide

## 5-Minute Setup

### 1. Prerequisites Check
- ✅ Python 3.11 or higher installed
- ✅ Azure CLI installed (optional, for easy authentication)
- ✅ Git installed

### 2. Clone & Setup

```powershell
# Clone repository
git clone <your-repo-url>
cd Tenant_Audit

# Run automated setup
.\setup.ps1
```

### 3. Configure Azure Authentication

**Option A: Using Azure CLI (Recommended for local development)**
```powershell
az login
```

**Option B: Using Service Principal**

Edit `.env` file:
```env
AZURE_TENANT_ID=your-tenant-id
AZURE_CLIENT_ID=your-client-id
AZURE_CLIENT_SECRET=your-client-secret
```

To create a service principal:
```bash
az ad sp create-for-rbac --name "sp-tenant-audit" --role "Reader"
```

### 4. Run the Application

```powershell
# Activate virtual environment (if not already activated)
.\venv\Scripts\Activate.ps1

# Start the application
python -m app.main
```

Or using uvicorn directly:
```powershell
uvicorn app.main:app --reload
```

### 5. Access the Dashboard

Open your browser to: **http://localhost:8000**

## First Steps

### 1. Check Authentication
- Navigate to the Dashboard
- Look for the authentication status banner
- Should show "Authentication successful" in green

### 2. View Subscriptions
- Click "Subscriptions" in the navigation
- See all your Azure subscriptions
- Click "View Resources" on any subscription

### 3. Explore Resources
- Click "Resources" to see all resources across subscriptions
- Use filters to find specific resource types or locations
- Export data as JSON or CSV

### 4. Review Recommendations
- Click "Advisor" for Azure Advisor recommendations
- See cost optimization, performance, and security suggestions
- Click "Defender" for security-specific findings

### 5. Clean Up Resources (Use with caution!)
- Click "Cleanup" for resource deletion tools
- Delete individual resources or entire resource groups
- ⚠️ **Warning**: Deletions are permanent!

## Common Tasks

### Export Resource Inventory
1. Go to "Resources" section
2. Click "Export JSON" or "Export CSV"
3. File downloads automatically

### Find High-Impact Advisor Recommendations
1. Go to "Advisor" section
2. Look for "High" impact items in the table
3. Review solutions and impacted resources

### Delete a Test Resource
1. Go to "Cleanup" section
2. Enter the full resource ID
3. Check the confirmation box
4. Click "Delete Resource"

## Troubleshooting

### Authentication Failed
```powershell
# Re-login with Azure CLI
az login --tenant your-tenant-id

# Or verify service principal credentials in .env
```

### No Subscriptions Found
- Verify your account has access to subscriptions
- Check role assignments: `az role assignment list --assignee your-email`

### Port 8000 Already in Use
```powershell
# Use a different port
uvicorn app.main:app --port 8080
```

### Import Errors
```powershell
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

## Development Mode

### Enable Debug Mode
Edit `.env`:
```env
DEBUG=True
LOG_LEVEL=DEBUG
```

### Run Tests
```powershell
pytest tests/ -v
```

### Code Formatting
```powershell
black app/
flake8 app/
```

## Docker Quick Start

### Build and Run
```powershell
# Build image
docker build -t azure-tenant-audit -f docker/Dockerfile .

# Run container
docker run -p 8000:8000 --env-file .env azure-tenant-audit
```

### Using Docker Compose
```powershell
cd docker
docker-compose up
```

## Security Reminders

- 🔒 Never commit `.env` files
- 🔑 Use Azure Key Vault in production
- 👤 Follow principle of least privilege
- 📝 Enable audit logging for deletions
- 🔄 Rotate credentials regularly

## Next Steps

- 📖 Read the full [README.md](../README.md)
- 🚀 Review [deployment guide](deployment.md)
- 🤝 Check [contributing guidelines](../CONTRIBUTING.md)
- 📚 Explore API docs at http://localhost:8000/api/docs

## Getting Help

- Check existing GitHub issues
- Review logs: Look for error messages in the console
- Enable debug mode for detailed logging
- Contact your team's Azure administrator for permission issues

---

**Ready to audit? Let's go! 🎯**
