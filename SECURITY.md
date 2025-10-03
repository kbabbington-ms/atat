# Security Policy

## Supported Versions

We release patches for security vulnerabilities for the following versions:

| Version | Supported          |
| ------- | ------------------ |
| 1.0.x   | :white_check_mark: |
| < 1.0   | :x:                |

## Reporting a Vulnerability

**Please do not report security vulnerabilities through public GitHub issues.**

If you discover a security vulnerability, please follow these steps:

### 1. **DO NOT** disclose the vulnerability publicly

- Do not open a public issue
- Do not discuss in public channels
- Do not share details on social media

### 2. Report the vulnerability privately

Send an email to: **security@yourcompany.com** (replace with your actual security contact)

Include the following information:

```
Subject: [SECURITY] Azure Tenant Audit - <Brief Description>

- Type of vulnerability (e.g., authentication bypass, data exposure)
- Full description of the vulnerability
- Steps to reproduce
- Potential impact
- Affected versions
- Any suggested fixes (optional)
```

### 3. What to expect

- **Acknowledgment**: Within 48 hours of your report
- **Initial Assessment**: Within 5 business days
- **Status Updates**: Every 5 business days until resolution
- **Fix Timeline**: Critical issues within 7 days, others within 30 days
- **Credit**: We will credit you in the security advisory (if desired)

## Security Best Practices

### For Users

#### Authentication
- ✅ Use Azure Managed Identity when possible
- ✅ Use Service Principal with minimal permissions
- ✅ Rotate credentials every 90 days
- ✅ Store secrets in Azure Key Vault
- ❌ Never commit credentials to Git
- ❌ Never use personal accounts for automation

#### Authorization
- ✅ Follow principle of least privilege
- ✅ Use Azure RBAC roles appropriately:
  - **Reader**: For inventory and recommendations
  - **Contributor**: Only if deletion is required
- ✅ Use separate service principals for different environments
- ❌ Never use Owner role for applications

#### Network Security
- ✅ Use HTTPS in production
- ✅ Enable Azure Private Endpoints when possible
- ✅ Restrict access with Azure Firewall/NSG
- ✅ Use VNet integration for production deployments
- ❌ Never expose application directly to internet without protection

#### Data Protection
- ✅ Enable encryption at rest
- ✅ Enable encryption in transit (TLS 1.2+)
- ✅ Sanitize logs (no credentials/tokens)
- ✅ Implement audit logging for deletions
- ❌ Never log sensitive data

### For Developers

#### Code Security
```python
# Good: Input validation
from pydantic import BaseModel, validator

class ResourceRequest(BaseModel):
    resource_id: str
    
    @validator("resource_id")
    def validate_id(cls, v):
        if not v.startswith("/subscriptions/"):
            raise ValueError("Invalid resource ID")
        return v

# Bad: No validation
def delete_resource(resource_id: str):
    # Direct deletion without validation
    client.delete(resource_id)
```

#### Dependency Management
- ✅ Run `pip-audit` regularly
- ✅ Keep dependencies updated
- ✅ Review security advisories
- ✅ Pin dependency versions in production

```powershell
# Check for vulnerabilities
pip-audit

# Update dependencies
pip install --upgrade -r requirements.txt
```

#### Secrets Management
```python
# Good: Environment variables
import os
secret = os.getenv("AZURE_CLIENT_SECRET")

# Bad: Hardcoded
secret = "abc123..."  # NEVER!
```

#### Error Handling
```python
# Good: Safe error messages
try:
    resource = get_resource(id)
except ResourceNotFound:
    raise HTTPException(404, "Resource not found")

# Bad: Leak internal details
except Exception as e:
    raise HTTPException(500, f"Error: {e}")  # May expose secrets
```

## Security Checklist

### Before Deployment

- [ ] All secrets in Azure Key Vault or managed identity
- [ ] HTTPS enabled with valid certificate
- [ ] CORS configured with specific origins (not `*`)
- [ ] Rate limiting enabled
- [ ] Input validation on all endpoints
- [ ] Error messages sanitized
- [ ] Logging excludes sensitive data
- [ ] Dependencies scanned for vulnerabilities
- [ ] Security headers configured
- [ ] Authentication required on all endpoints
- [ ] RBAC properly configured

### Production Configuration

#### Environment Variables
```env
# Required
AZURE_TENANT_ID=your-tenant-id
AZURE_CLIENT_ID=your-client-id  # Or use Managed Identity

# Security
REQUIRE_AUTH=True
CORS_ORIGINS=https://yourdomain.com
MAX_REQUESTS_PER_MINUTE=100

# Never in production
DEBUG=False
LOG_LEVEL=INFO  # Not DEBUG
```

#### FastAPI Security Headers
```python
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://yourdomain.com"],  # Not ["*"]
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)

app.add_middleware(
    TrustedHostMiddleware,
    allowed_hosts=["yourdomain.com", "*.yourdomain.com"]
)
```

## Known Security Considerations

### Resource Deletion
⚠️ **High Risk Operation**
- Deletions are permanent and cannot be undone
- Requires Contributor or higher role
- Should be restricted to authorized users only
- Recommend implementing additional approval workflow

**Mitigation:**
- Add confirmation dialogs in UI
- Implement audit logging
- Add soft-delete capability
- Require MFA for deletions

### Credential Storage
⚠️ **Sensitive Data**
- `.env` file contains credentials
- Must be excluded from version control
- Should not be in Docker images

**Mitigation:**
- `.env` in `.gitignore` ✅
- Use Azure Key Vault in production ✅
- Use Managed Identity when possible ✅
- Encrypt sensitive files at rest

### API Exposure
⚠️ **Authentication Required**
- All API endpoints should require authentication
- Current implementation assumes trusted network

**Mitigation:**
- Implement OAuth 2.0 / Azure AD authentication
- Use API keys with rotation
- Enable Azure API Management
- Implement rate limiting

### Data Exposure
⚠️ **Sensitive Information**
- Resource data may contain sensitive information
- Subscription details are visible to users
- Recommendations may reveal security issues

**Mitigation:**
- Implement role-based access control
- Audit data access
- Sanitize output based on user permissions
- Enable Azure Private Link

## Security Headers Reference

Add these headers in production:

```python
from fastapi import FastAPI
from fastapi.responses import Response

@app.middleware("http")
async def add_security_headers(request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["X-XSS-Protection"] = "1; mode=block"
    response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
    response.headers["Content-Security-Policy"] = "default-src 'self'"
    return response
```

## Compliance

This application should be deployed in compliance with:

- **Azure Security Baseline**
- **CIS Azure Foundations Benchmark**
- **Your organization's security policies**

Regular security reviews should include:
- [ ] Quarterly access reviews
- [ ] Monthly dependency updates
- [ ] Weekly security log reviews
- [ ] Annual penetration testing
- [ ] Continuous vulnerability scanning

## Additional Resources

- [Azure Security Best Practices](https://docs.microsoft.com/en-us/azure/security/fundamentals/best-practices-and-patterns)
- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [FastAPI Security](https://fastapi.tiangolo.com/tutorial/security/)
- [Azure Well-Architected Framework - Security](https://docs.microsoft.com/en-us/azure/architecture/framework/security/)

## Contact

For security concerns, contact:
- **Email**: security@yourcompany.com
- **Response Time**: 48 hours
- **Encryption**: PGP key available on request

---

**Last Updated**: 2024-01-XX  
**Version**: 1.0
