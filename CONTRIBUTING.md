# Contributing to Azure Tenant Audit

Thank you for considering contributing to this project! This document provides guidelines and best practices for contributing.

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [Development Workflow](#development-workflow)
- [Coding Standards](#coding-standards)
- [Testing Guidelines](#testing-guidelines)
- [Commit Message Guidelines](#commit-message-guidelines)
- [Pull Request Process](#pull-request-process)
- [Project Structure](#project-structure)

## Code of Conduct

- Be respectful and inclusive
- Welcome newcomers and help them get started
- Focus on constructive feedback
- Prioritize security and privacy

## Getting Started

### 1. Fork and Clone

```bash
# Fork the repository on GitHub
# Then clone your fork
git clone https://github.com/your-username/Tenant_Audit.git
cd Tenant_Audit

# Add upstream remote
git remote add upstream https://github.com/original-owner/Tenant_Audit.git
```

### 2. Set Up Development Environment

```powershell
# Run setup script
.\setup.ps1

# Install development dependencies
pip install -r requirements-dev.txt

# Verify installation
pytest tests/ --collect-only
```

### 3. Create a Feature Branch

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b bugfix/issue-number-description
```

## Development Workflow

### 1. Keep Your Fork Updated

```bash
git fetch upstream
git checkout main
git merge upstream/main
git push origin main
```

### 2. Make Your Changes

- Write clear, concise code
- Follow existing patterns and conventions
- Add tests for new functionality
- Update documentation as needed

### 3. Test Your Changes

```powershell
# Run all tests
pytest tests/ -v

# Run with coverage
pytest tests/ --cov=app --cov-report=html

# Run specific test file
pytest tests/test_inventory.py -v

# Run linting
flake8 app/
black app/ --check
mypy app/

# Run security scan
bandit -r app/
```

### 4. Commit Your Changes

```bash
git add .
git commit -m "feat: add new feature description"
```

### 5. Push and Create Pull Request

```bash
git push origin feature/your-feature-name
```

Then create a pull request on GitHub.

## Coding Standards

### Python Code Style

We follow [PEP 8](https://pep8.org/) with some modifications:

```python
# Use Black for formatting
black app/ tests/

# Line length: 88 characters (Black default)
# Use double quotes for strings
# Use type hints for all functions

# Example function
async def get_resources(
    subscription_id: str,
    resource_type: Optional[str] = None
) -> List[ResourceModel]:
    """Get resources from a subscription.
    
    Args:
        subscription_id: Azure subscription ID
        resource_type: Optional resource type filter
        
    Returns:
        List of resource models
        
    Raises:
        ValueError: If subscription ID is invalid
        AzureError: If Azure API call fails
    """
    # Implementation
    pass
```

### Import Ordering

Use `isort` for consistent imports:

```python
# Standard library imports
import os
from typing import List, Optional

# Third-party imports
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

# Local imports
from app.config import get_settings
from app.services.azure_auth import AzureAuthService
```

### Naming Conventions

- **Classes**: PascalCase (`AzureInventoryService`)
- **Functions/Methods**: snake_case (`get_all_resources`)
- **Constants**: UPPER_SNAKE_CASE (`MAX_RETRY_ATTEMPTS`)
- **Private methods**: Leading underscore (`_internal_method`)
- **Type hints**: Use everywhere possible

### Error Handling

```python
# Good: Specific error handling
try:
    resources = await client.list()
except ResourceNotFoundError:
    logger.warning(f"Resource not found: {resource_id}")
    return []
except AzureError as e:
    logger.error(f"Azure API error: {e}")
    raise HTTPException(status_code=500, detail=str(e))

# Bad: Bare except
try:
    resources = await client.list()
except:
    pass
```

### Logging

```python
import logging

logger = logging.getLogger(__name__)

# Use appropriate log levels
logger.debug("Detailed diagnostic information")
logger.info("General informational message")
logger.warning("Warning about potential issues")
logger.error("Error that needs attention")
logger.critical("Critical error requiring immediate action")

# Include context in log messages
logger.info(f"Retrieved {len(resources)} resources from subscription {sub_id}")
```

## Testing Guidelines

### Test Structure

```python
# tests/test_feature.py
import pytest
from unittest.mock import Mock, patch

class TestFeature:
    """Tests for Feature functionality."""
    
    def test_basic_functionality(self):
        """Test that basic feature works."""
        # Arrange
        input_data = "test"
        
        # Act
        result = function_under_test(input_data)
        
        # Assert
        assert result == expected_output
    
    @pytest.mark.asyncio
    async def test_async_functionality(self):
        """Test async feature."""
        result = await async_function()
        assert result is not None
    
    def test_error_handling(self):
        """Test that errors are handled correctly."""
        with pytest.raises(ValueError):
            function_with_invalid_input()
```

### Mocking Azure SDK

```python
@patch("app.services.azure_inventory.SubscriptionClient")
def test_get_subscriptions(mock_client):
    """Test subscription retrieval."""
    # Setup mock
    mock_sub = Mock()
    mock_sub.subscription_id = "test-sub-id"
    mock_sub.display_name = "Test Subscription"
    mock_client.return_value.subscriptions.list.return_value = [mock_sub]
    
    # Test
    service = AzureInventoryService()
    result = service.get_subscriptions()
    
    # Verify
    assert len(result) == 1
    assert result[0].subscription_id == "test-sub-id"
```

### Test Coverage

- Aim for 80%+ code coverage
- Focus on critical paths and error handling
- Don't test external libraries
- Use integration test markers for slow tests

```python
@pytest.mark.integration
@pytest.mark.slow
async def test_real_azure_connection():
    """Integration test with real Azure (slow)."""
    # Only runs when explicitly requested
    pass
```

## Commit Message Guidelines

We follow [Conventional Commits](https://www.conventionalcommits.org/):

### Format

```
<type>(<scope>): <subject>

<body>

<footer>
```

### Types

- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting, no logic change)
- `refactor`: Code refactoring
- `test`: Adding or updating tests
- `chore`: Maintenance tasks
- `perf`: Performance improvements
- `ci`: CI/CD changes

### Examples

```bash
# Feature
git commit -m "feat(inventory): add resource tagging support"

# Bug fix
git commit -m "fix(auth): resolve token refresh issue"

# Breaking change
git commit -m "feat(api)!: change endpoint response format

BREAKING CHANGE: /api/resources now returns paginated response"

# Multiple changes
git commit -m "chore: update dependencies

- Update azure-identity to 1.15.0
- Update fastapi to 0.104.0
- Update pytest to 7.4.3"
```

## Pull Request Process

### 1. Before Submitting

- [ ] Code follows style guidelines
- [ ] All tests pass locally
- [ ] New tests added for new features
- [ ] Documentation updated
- [ ] No commented-out code
- [ ] No debug statements

### 2. PR Description Template

```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Testing
Describe testing performed

## Checklist
- [ ] Code follows style guidelines
- [ ] Tests pass
- [ ] Documentation updated
- [ ] No breaking changes (or documented)

## Screenshots (if applicable)
Add screenshots for UI changes
```

### 3. Review Process

- At least one approval required
- All CI checks must pass
- Address review comments
- Keep PR focused (one feature/fix per PR)

### 4. After Approval

- Squash commits if needed
- Merge to main
- Delete feature branch

## Project Structure

```
Tenant_Audit/
├── app/
│   ├── __init__.py           # App initialization
│   ├── config.py             # Configuration (Settings class)
│   ├── main.py               # FastAPI app entry point
│   ├── models/
│   │   └── schemas.py        # Pydantic models
│   ├── routes/               # API endpoints
│   │   ├── inventory.py      # /api/inventory/*
│   │   ├── advisor.py        # /api/advisor/*
│   │   ├── defender.py       # /api/defender/*
│   │   └── cleanup.py        # /api/cleanup/*
│   ├── services/             # Business logic
│   │   ├── azure_auth.py     # Authentication
│   │   ├── azure_inventory.py # Resource inventory
│   │   ├── azure_advisor.py  # Advisor integration
│   │   ├── azure_defender.py # Defender integration
│   │   └── azure_cleanup.py  # Resource deletion
│   ├── static/               # Frontend assets
│   │   ├── css/
│   │   └── js/
│   └── templates/            # HTML templates
├── tests/                    # Test suite
├── docker/                   # Docker configuration
├── docs/                     # Documentation
└── .github/workflows/        # CI/CD pipelines
```

### Adding New Features

#### 1. New Service
```python
# app/services/azure_newservice.py
from app.services.azure_auth import AzureAuthService

class AzureNewService:
    def __init__(self):
        self.auth = AzureAuthService()
        self.credential = self.auth.get_credential()
```

#### 2. New API Route
```python
# app/routes/newfeature.py
from fastapi import APIRouter, HTTPException

router = APIRouter(prefix="/api/newfeature", tags=["newfeature"])

@router.get("/")
async def get_data():
    return {"message": "New feature"}
```

#### 3. Register Route
```python
# app/main.py
from app.routes import newfeature

app.include_router(newfeature.router)
```

#### 4. Add Tests
```python
# tests/test_newfeature.py
def test_new_feature():
    assert True  # Add real tests
```

## Security Considerations

### Handling Credentials

```python
# Good: Use environment variables
client_id = os.getenv("AZURE_CLIENT_ID")

# Bad: Hardcoded credentials
client_id = "abc123-..."  # NEVER DO THIS
```

### Input Validation

```python
# Good: Validate all inputs
from pydantic import BaseModel, validator

class ResourceRequest(BaseModel):
    resource_id: str
    
    @validator("resource_id")
    def validate_resource_id(cls, v):
        if not v.startswith("/subscriptions/"):
            raise ValueError("Invalid resource ID format")
        return v
```

### Sensitive Data Logging

```python
# Good: Sanitize logs
logger.info(f"Deleted resource: {resource_id}")

# Bad: Log sensitive data
logger.info(f"Auth with secret: {client_secret}")  # NEVER DO THIS
```

## Documentation

### Docstrings

Use Google-style docstrings:

```python
def complex_function(param1: str, param2: int = 0) -> dict:
    """Short description of function.
    
    Longer description with more details about what the function
    does, edge cases, etc.
    
    Args:
        param1: Description of first parameter
        param2: Description of second parameter with default
        
    Returns:
        Dictionary with results containing:
            - key1: Description
            - key2: Description
            
    Raises:
        ValueError: When param1 is empty
        RuntimeError: When operation fails
        
    Example:
        >>> result = complex_function("test", 42)
        >>> print(result['key1'])
        'value1'
    """
    pass
```

### README Updates

Update README.md when adding:
- New features
- New configuration options
- New dependencies
- Breaking changes

## Getting Help

- 💬 Open an issue for bugs or feature requests
- 📧 Contact maintainers for security issues
- 📖 Check existing documentation
- 🔍 Search closed issues for similar problems

## Recognition

Contributors will be recognized in:
- README.md contributors section
- Release notes
- Project documentation

Thank you for contributing! 🎉
