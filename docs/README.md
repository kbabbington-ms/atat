# Documentation

Welcome to the Azure Tenant Audit documentation! This directory contains comprehensive guides to help you get started, deploy, and contribute to the project.

## 📚 Available Documentation

### Getting Started
- **[Quick Start Guide](quickstart.md)** - Get up and running in 5 minutes
  - Prerequisites
  - Installation steps
  - First-time setup
  - Basic usage
  - Troubleshooting

### Deployment
- **[Deployment Guide](deployment.md)** - Deploy to production
  - Azure App Service deployment
  - Azure Container Instances deployment
  - Docker deployment
  - Authentication configuration
  - Production best practices
  - Troubleshooting

### Project Files
- **[README](../README.md)** - Main project overview
  - Features overview
  - Architecture
  - Installation
  - Configuration
  - Usage examples

- **[CONTRIBUTING](../CONTRIBUTING.md)** - Contribution guidelines
  - Development workflow
  - Coding standards
  - Testing guidelines
  - Pull request process

- **[CHANGELOG](../CHANGELOG.md)** - Version history
  - Release notes
  - Breaking changes
  - New features
  - Bug fixes

- **[SECURITY](../SECURITY.md)** - Security policy
  - Vulnerability reporting
  - Security best practices
  - Known security considerations
  - Compliance information

## 🎯 Quick Links by Task

### I want to...

#### Set up the project locally
1. Read the [Quick Start Guide](quickstart.md)
2. Run `.\setup.ps1`
3. Configure `.env` file
4. Start the application

#### Deploy to production
1. Read the [Deployment Guide](deployment.md)
2. Choose deployment method
3. Configure Azure credentials
4. Follow deployment steps

#### Contribute to the project
1. Read [CONTRIBUTING](../CONTRIBUTING.md)
2. Fork the repository
3. Set up development environment
4. Create feature branch
5. Submit pull request

#### Report a security issue
1. Read [SECURITY](../SECURITY.md)
2. Email security@yourcompany.com
3. Do not disclose publicly

#### Understand the architecture
1. Read [README - Architecture](../README.md#architecture)
2. Review service layer in `app/services/`
3. Review API routes in `app/routes/`

## 📖 Documentation Structure

```
docs/
├── README.md              # This file - Documentation index
├── quickstart.md          # 5-minute setup guide
└── deployment.md          # Production deployment guide
```

## 🔗 External Resources

### Azure Documentation
- [Azure SDK for Python](https://docs.microsoft.com/en-us/azure/developer/python/)
- [Azure Resource Manager](https://docs.microsoft.com/en-us/azure/azure-resource-manager/)
- [Azure Advisor](https://docs.microsoft.com/en-us/azure/advisor/)
- [Microsoft Defender for Cloud](https://docs.microsoft.com/en-us/azure/defender-for-cloud/)

### Framework Documentation
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Pydantic Documentation](https://docs.pydantic.dev/)
- [pytest Documentation](https://docs.pytest.org/)

### Deployment Platforms
- [Azure App Service](https://docs.microsoft.com/en-us/azure/app-service/)
- [Azure Container Instances](https://docs.microsoft.com/en-us/azure/container-instances/)
- [Docker Documentation](https://docs.docker.com/)

## 🆘 Getting Help

### Common Issues

#### Authentication Errors
- See [Quick Start - Troubleshooting](quickstart.md#troubleshooting)
- Check Azure credentials in `.env`
- Verify Azure role assignments

#### Installation Problems
- Ensure Python 3.11+ is installed
- Run `.\setup.ps1` to install dependencies
- Check for error messages in console

#### Deployment Issues
- See [Deployment Guide - Troubleshooting](deployment.md#troubleshooting)
- Verify Azure permissions
- Check application logs

### Support Channels
- 📋 [GitHub Issues](https://github.com/your-repo/issues) - Bug reports and feature requests
- 💬 [Discussions](https://github.com/your-repo/discussions) - Questions and community support
- 📧 Email - security@yourcompany.com (security issues only)

## 🎓 Learning Path

### For New Users
1. **Quick Start** → Install and run locally
2. **README** → Understand features and architecture
3. **Deployment** → Deploy to Azure

### For Contributors
1. **CONTRIBUTING** → Learn development workflow
2. **Quick Start** → Set up local environment
3. **README** → Understand codebase structure
4. **SECURITY** → Learn security best practices

### For DevOps Engineers
1. **Deployment Guide** → Production deployment options
2. **CI/CD Workflows** → Review `.github/workflows/`
3. **Docker Configuration** → Review `docker/` directory
4. **SECURITY** → Security and compliance

## 📝 Documentation Standards

When contributing documentation:
- Use clear, concise language
- Include code examples
- Add screenshots for UI features
- Keep information up-to-date
- Follow markdown best practices
- Test all commands and steps

## 🔄 Keeping Documentation Updated

Documentation is maintained alongside code:
- Update docs in the same PR as code changes
- Add entries to CHANGELOG.md for all releases
- Keep README.md features list current
- Update deployment guides for new configurations

## ✨ Contributing to Documentation

Documentation improvements are always welcome!

To contribute:
1. Identify gaps or unclear sections
2. Fork the repository
3. Make documentation changes
4. Submit a pull request
5. Tag with `documentation` label

Good documentation contributions:
- Fix typos and grammar
- Add missing examples
- Clarify confusing sections
- Add troubleshooting tips
- Update outdated information

## 📊 Documentation Metrics

We aim for:
- ✅ 100% of features documented
- ✅ Code examples for all APIs
- ✅ Setup guides for all deployment methods
- ✅ Troubleshooting for common issues
- ✅ Security best practices coverage

---

**Last Updated**: 2024-01-XX  
**Documentation Version**: 1.0

For questions about documentation, open an issue or submit a pull request!
