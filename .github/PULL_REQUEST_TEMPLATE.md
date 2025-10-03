# Pull Request

## Description
<!-- Provide a clear and concise description of your changes -->

## Type of Change
<!-- Check all that apply -->
- [ ] 🐛 Bug fix (non-breaking change which fixes an issue)
- [ ] ✨ New feature (non-breaking change which adds functionality)
- [ ] 💥 Breaking change (fix or feature that would cause existing functionality to not work as expected)
- [ ] 📝 Documentation update
- [ ] 🎨 Code style update (formatting, renaming)
- [ ] ♻️ Code refactoring (no functional changes)
- [ ] ⚡ Performance improvement
- [ ] ✅ Test update
- [ ] 🔧 Configuration change
- [ ] 🚀 Build or CI/CD change

## Related Issues
<!-- Link to related issues using #issue_number -->
Closes #
Relates to #

## Changes Made
<!-- List the specific changes made in this PR -->
- Change 1
- Change 2
- Change 3

## Testing
<!-- Describe the tests you ran and how to reproduce them -->

### Test Environment
- **OS**: 
- **Python Version**: 
- **Azure Subscriptions**: 

### Test Steps
1. Step 1
2. Step 2
3. Step 3

### Test Results
<!-- Paste test output or describe results -->
```
pytest output or description
```

## Screenshots (if applicable)
<!-- Add screenshots for UI changes -->

### Before
<!-- Screenshot or description before changes -->

### After
<!-- Screenshot or description after changes -->

## Checklist
<!-- Check all boxes that apply -->

### Code Quality
- [ ] My code follows the project's style guidelines
- [ ] I have run `black` for code formatting
- [ ] I have run `flake8` and fixed linting issues
- [ ] I have run `mypy` and fixed type checking issues
- [ ] I have run `isort` to organize imports
- [ ] My code is properly commented and documented

### Testing
- [ ] I have added tests that prove my fix is effective or that my feature works
- [ ] New and existing unit tests pass locally with my changes
- [ ] I have run `pytest` with coverage and maintained/improved coverage
- [ ] I have tested this in a real Azure environment (if applicable)

### Documentation
- [ ] I have updated the README.md (if applicable)
- [ ] I have updated the CHANGELOG.md with my changes
- [ ] I have added/updated docstrings for new/modified functions
- [ ] I have updated the API documentation (if applicable)
- [ ] I have updated the deployment guide (if applicable)

### Security
- [ ] My changes don't introduce security vulnerabilities
- [ ] I have run `bandit` security scan
- [ ] I have not committed any secrets or credentials
- [ ] I have validated all user inputs

### Breaking Changes
- [ ] This PR includes no breaking changes
- [ ] If breaking changes exist, I have documented them clearly
- [ ] I have updated the migration guide (if applicable)

## Deployment Notes
<!-- Any special considerations for deployment? -->
- [ ] Requires new environment variables
- [ ] Requires database migration
- [ ] Requires configuration changes
- [ ] Requires Azure permissions changes

### New Environment Variables
<!-- List any new environment variables required -->
```env
VARIABLE_NAME=description
```

### Azure RBAC Changes
<!-- List any new Azure role requirements -->
- Required Role: Reader, Contributor, etc.
- Resource Scope: Subscription, Resource Group, etc.

## Performance Impact
<!-- Describe any performance implications -->
- [ ] No performance impact
- [ ] Improves performance
- [ ] May impact performance (explain below)

**Details**:

## Rollback Plan
<!-- How to rollback if this PR causes issues -->
1. Rollback step 1
2. Rollback step 2

## Additional Notes
<!-- Any additional information reviewers should know -->

## Reviewer Checklist (for maintainers)
- [ ] Code review completed
- [ ] Tests reviewed and passed
- [ ] Documentation reviewed
- [ ] Security considerations reviewed
- [ ] Performance implications reviewed
- [ ] Breaking changes documented
- [ ] CI/CD pipeline passed

---

## For Reviewers
**Focus Areas**: 
<!-- What should reviewers pay special attention to? -->

**Questions for Reviewers**:
<!-- Any specific questions or concerns? -->
