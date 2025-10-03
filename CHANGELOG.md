# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Planned
- OAuth 2.0 / Azure AD authentication
- Multi-factor authentication support
- Advanced filtering and search capabilities
- Resource tagging management
- Cost analysis integration
- Scheduled report generation
- Email notifications for recommendations
- Bulk resource operations
- Resource lifecycle management
- Custom dashboards and widgets

## [1.0.0] - 2024-01-XX

### Added

#### Core Features
- **Azure Tenant Audit**: Complete inventory of Azure resources across multiple subscriptions
- **Resource Inventory**: View and manage all Azure resources
  - List all subscriptions
  - View resources by subscription or across all subscriptions
  - Filter by resource type, location, and resource group
  - Export data as JSON or CSV
- **Azure Advisor Integration**: View cost optimization, performance, security, and operational excellence recommendations
  - Category-based filtering
  - Impact level indicators
  - Detailed recommendation descriptions
  - Affected resources tracking
- **Microsoft Defender for Cloud Integration**: Security recommendations and alerts
  - Severity-based filtering
  - Security findings across all subscriptions
  - Actionable remediation guidance
- **Resource Cleanup**: Safe deletion of resources and resource groups
  - Individual resource deletion by ID
  - Resource group deletion with confirmation
  - Validation before deletion
  - Async operation tracking

#### Web Application
- **Modern Web UI**: Responsive single-page application
  - Bootstrap 5.3.2 design
  - Mobile-friendly responsive layout
  - Dark/light theme support
  - Interactive charts with Chart.js
- **Dashboard**: Real-time overview of Azure environment
  - Subscription count
  - Total resource count
  - Advisor recommendations summary
  - Defender recommendations summary
  - Resource distribution charts
- **Navigation**: Intuitive section-based navigation
  - Dashboard
  - Subscriptions
  - Resources
  - Advisor Recommendations
  - Defender Recommendations
  - Cleanup Tools

#### API
- **RESTful API**: Complete FastAPI backend with automatic documentation
  - `/api/inventory/*`: Resource inventory endpoints
  - `/api/advisor/*`: Advisor recommendations endpoints
  - `/api/defender/*`: Defender recommendations endpoints
  - `/api/cleanup/*`: Resource deletion endpoints
  - `/health`: Health check endpoint
  - `/api/docs`: Interactive API documentation (Swagger UI)
  - `/api/redoc`: Alternative API documentation (ReDoc)

#### Authentication
- **Multiple Authentication Methods**:
  - Azure Service Principal (Client ID + Secret)
  - Azure Managed Identity
  - Azure CLI authentication
  - Interactive browser authentication (fallback)
- **Credential Management**: Singleton pattern for efficient credential sharing

#### Configuration
- **Environment-based Configuration**:
  - `.env` file support for local development
  - Azure Key Vault integration ready
  - Pydantic Settings for type-safe configuration
  - Separate development/production settings

#### DevOps & CI/CD
- **GitHub Actions CI Pipeline**:
  - Python 3.11 and 3.12 matrix testing
  - Dependency caching for faster builds
  - Code quality checks (flake8, black, mypy, isort)
  - Security scanning with bandit
  - Test execution with coverage reporting
  - Docker image building and caching
- **GitHub Actions CD Pipeline**:
  - Automated Azure Web App deployment
  - Docker Hub image publishing
  - Tag-based versioning
  - Manual workflow dispatch option

#### Docker Support
- **Containerization**:
  - Multi-stage Dockerfile with Python 3.11-slim
  - Non-root user for security
  - Health check endpoint
  - Production-ready configuration
- **Docker Compose**: Local development orchestration
  - Environment variable injection
  - Volume mounting for development
  - Port mapping and networking

#### Testing
- **Comprehensive Test Suite**:
  - pytest framework with async support
  - Unit tests for all services
  - Mock-based testing for Azure SDK
  - Integration test markers
  - Coverage reporting (80%+ target)
  - Test fixtures for common scenarios

#### Documentation
- **Complete Documentation**:
  - Comprehensive README with quick start
  - Deployment guide for multiple platforms
  - Quick start guide for new users
  - Contributing guidelines
  - Security policy
  - Architecture documentation
  - API documentation (auto-generated)

#### Code Quality
- **Linting & Formatting**:
  - flake8 for code linting
  - black for code formatting
  - mypy for static type checking
  - isort for import sorting
  - bandit for security checks
- **Code Standards**:
  - PEP 8 compliance
  - Type hints throughout
  - Comprehensive docstrings
  - Consistent error handling

### Technical Details

#### Dependencies
- **Backend Framework**: FastAPI 0.104.1
- **Azure SDK**: 
  - azure-identity 1.15.0
  - azure-mgmt-resource 23.0.1
  - azure-mgmt-subscription 3.1.1
  - azure-mgmt-advisor 9.0.0
  - azure-mgmt-security 5.0.0
  - azure-mgmt-resourcegraph 8.0.0
- **Data Processing**: pandas 2.1.3
- **Configuration**: pydantic 2.5.0, pydantic-settings 2.1.0
- **Server**: uvicorn 0.24.0
- **Testing**: pytest 7.4.3, pytest-asyncio 0.21.1, pytest-cov 4.1.0

#### Architecture
- **Pattern**: Service-oriented architecture
- **Services Layer**: Isolated Azure SDK interactions
- **Routes Layer**: RESTful API endpoints
- **Models Layer**: Pydantic schemas for validation
- **Frontend**: Vanilla JavaScript with Bootstrap 5
- **Authentication**: Singleton pattern for credential sharing

#### Performance
- **Async Operations**: Async/await throughout for optimal performance
- **Caching**: Credential caching to minimize authentication calls
- **Resource Graph**: Efficient multi-subscription queries
- **Lazy Loading**: On-demand data fetching in UI

#### Security
- **Authentication Required**: Azure credentials required for all operations
- **Input Validation**: Pydantic models validate all inputs
- **CORS Configuration**: Configurable allowed origins
- **Error Sanitization**: No sensitive data in error messages
- **Confirmation Dialogs**: Required for destructive operations
- **Non-root Docker User**: Security-hardened container
- **Dependency Scanning**: Automated vulnerability checks

### Installation
```powershell
# Clone repository
git clone <repository-url>
cd Tenant_Audit

# Run automated setup
.\setup.ps1

# Configure Azure credentials in .env file

# Run application
python -m app.main
```

### Configuration
Required environment variables:
```env
# Azure Authentication (choose one method)
AZURE_TENANT_ID=your-tenant-id
AZURE_CLIENT_ID=your-client-id
AZURE_CLIENT_SECRET=your-client-secret

# Optional
DEBUG=False
LOG_LEVEL=INFO
CORS_ORIGINS=*
```

### Usage Examples

#### Get All Subscriptions
```bash
curl http://localhost:8000/api/inventory/subscriptions
```

#### Get Resources in a Subscription
```bash
curl http://localhost:8000/api/inventory/resources/subscription/{subscription-id}
```

#### Get Advisor Recommendations
```bash
curl http://localhost:8000/api/advisor/recommendations
```

#### Delete a Resource
```bash
curl -X POST http://localhost:8000/api/cleanup/resource \
  -H "Content-Type: application/json" \
  -d '{
    "resource_id": "/subscriptions/.../resourceGroups/.../providers/.../...",
    "confirm": true
  }'
```

### Deployment Options
1. **Azure App Service**: PaaS deployment with managed infrastructure
2. **Azure Container Instances**: Serverless container deployment
3. **Docker**: Self-hosted containerized deployment
4. **Local Development**: Python virtual environment

### Known Limitations
- No built-in authentication/authorization (assumes trusted network)
- Resource deletions are permanent (no soft delete)
- No pagination for large resource lists (future enhancement)
- Single tenant support only
- Requires Reader role minimum (Contributor for deletions)

### Breaking Changes
None (initial release)

### Deprecations
None (initial release)

### Security
- Implemented secure credential handling
- Added input validation on all endpoints
- Enabled CORS with configurable origins
- Non-root user in Docker container
- Security scanning in CI/CD pipeline

### Contributors
- Initial development and architecture
- Azure SDK integration
- Frontend implementation
- CI/CD pipeline setup
- Documentation

## Version History

### [0.1.0] - Development
- Initial project setup
- Basic FastAPI structure
- Azure authentication proof of concept

---

## Release Notes Format

Each version follows this structure:

### [Version] - YYYY-MM-DD

#### Added
- New features and capabilities

#### Changed
- Changes to existing functionality

#### Deprecated
- Features scheduled for removal

#### Removed
- Removed features

#### Fixed
- Bug fixes

#### Security
- Security improvements and fixes

---

## Upcoming Releases

### [1.1.0] - Planned
- Enhanced authentication with Azure AD
- Resource tagging capabilities
- Advanced search and filtering
- Performance optimizations

### [1.2.0] - Planned
- Cost analysis integration
- Report scheduling and generation
- Email notifications
- Custom dashboard widgets

### [2.0.0] - Planned
- Multi-tenant support
- Role-based access control
- Audit logging and compliance reports
- Advanced automation workflows

---

**For detailed changes, see the [Git commit history](https://github.com/your-repo/commits/main).**

[unreleased]: https://github.com/your-repo/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/your-repo/releases/tag/v1.0.0
