# Deployment Guide

## Prerequisites

- Azure subscription with appropriate permissions
- Azure CLI installed
- Docker (optional, for container deployment)

## Option 1: Deploy to Azure App Service

### Step 1: Create Azure Resources

```bash
# Login to Azure
az login

# Set variables
RESOURCE_GROUP="rg-tenant-audit"
LOCATION="eastus"
APP_NAME="azure-tenant-audit-$(date +%s)"
APP_SERVICE_PLAN="plan-tenant-audit"

# Create resource group
az group create --name $RESOURCE_GROUP --location $LOCATION

# Create App Service Plan (Linux)
az appservice plan create \
    --name $APP_SERVICE_PLAN \
    --resource-group $RESOURCE_GROUP \
    --is-linux \
    --sku B1

# Create Web App
az webapp create \
    --name $APP_NAME \
    --resource-group $RESOURCE_GROUP \
    --plan $APP_SERVICE_PLAN \
    --runtime "PYTHON:3.11"
```

### Step 2: Configure Application Settings

```bash
# Set environment variables
az webapp config appsettings set \
    --name $APP_NAME \
    --resource-group $RESOURCE_GROUP \
    --settings \
        AZURE_TENANT_ID="your-tenant-id" \
        AZURE_CLIENT_ID="your-client-id" \
        AZURE_CLIENT_SECRET="your-client-secret" \
        SCM_DO_BUILD_DURING_DEPLOYMENT=true
```

### Step 3: Deploy Application

```bash
# Deploy from local repository
az webapp up \
    --name $APP_NAME \
    --resource-group $RESOURCE_GROUP \
    --runtime "PYTHON:3.11"

# Or deploy from GitHub
az webapp deployment source config \
    --name $APP_NAME \
    --resource-group $RESOURCE_GROUP \
    --repo-url https://github.com/yourusername/Tenant_Audit \
    --branch main \
    --manual-integration
```

## Option 2: Deploy with Docker

### Step 1: Build Docker Image

```bash
# Build image
docker build -t azure-tenant-audit:latest -f docker/Dockerfile .

# Test locally
docker run -p 8000:8000 --env-file .env azure-tenant-audit:latest
```

### Step 2: Push to Container Registry

```bash
# Azure Container Registry
ACR_NAME="acrtenant audit"
az acr create --resource-group $RESOURCE_GROUP --name $ACR_NAME --sku Basic
az acr login --name $ACR_NAME

# Tag and push
docker tag azure-tenant-audit:latest $ACR_NAME.azurecr.io/azure-tenant-audit:latest
docker push $ACR_NAME.azurecr.io/azure-tenant-audit:latest
```

### Step 3: Deploy Container

```bash
# Create Web App for Containers
az webapp create \
    --name $APP_NAME \
    --resource-group $RESOURCE_GROUP \
    --plan $APP_SERVICE_PLAN \
    --deployment-container-image-name $ACR_NAME.azurecr.io/azure-tenant-audit:latest

# Enable container registry authentication
az webapp config container set \
    --name $APP_NAME \
    --resource-group $RESOURCE_GROUP \
    --docker-custom-image-name $ACR_NAME.azurecr.io/azure-tenant-audit:latest \
    --docker-registry-server-url https://$ACR_NAME.azurecr.io
```

## Option 3: Deploy to Azure Container Instances

```bash
# Create container instance
az container create \
    --resource-group $RESOURCE_GROUP \
    --name tenant-audit-aci \
    --image $ACR_NAME.azurecr.io/azure-tenant-audit:latest \
    --cpu 1 \
    --memory 1 \
    --ports 8000 \
    --dns-name-label tenant-audit-$RANDOM \
    --environment-variables \
        AZURE_TENANT_ID="your-tenant-id" \
        AZURE_CLIENT_ID="your-client-id" \
    --secure-environment-variables \
        AZURE_CLIENT_SECRET="your-client-secret"
```

## Authentication Setup

### Service Principal

```bash
# Create service principal
az ad sp create-for-rbac \
    --name "sp-tenant-audit" \
    --role "Reader" \
    --scopes /subscriptions/{subscription-id}

# Output will provide:
# - appId (AZURE_CLIENT_ID)
# - password (AZURE_CLIENT_SECRET)
# - tenant (AZURE_TENANT_ID)
```

### Required Permissions

The service principal needs:
- **Reader** role on subscriptions (minimum)
- **Contributor** role for resource deletion
- **Security Reader** role for Defender recommendations

## Post-Deployment

### Verify Deployment

```bash
# Get app URL
az webapp show --name $APP_NAME --resource-group $RESOURCE_GROUP --query defaultHostName -o tsv

# Test health endpoint
curl https://$APP_NAME.azurewebsites.net/api/health
```

### Monitor Logs

```bash
# Enable logging
az webapp log config \
    --name $APP_NAME \
    --resource-group $RESOURCE_GROUP \
    --application-logging filesystem \
    --level information

# Stream logs
az webapp log tail --name $APP_NAME --resource-group $RESOURCE_GROUP
```

## Troubleshooting

### Authentication Issues

Check environment variables:
```bash
az webapp config appsettings list --name $APP_NAME --resource-group $RESOURCE_GROUP
```

### Application Errors

View logs:
```bash
az webapp log download --name $APP_NAME --resource-group $RESOURCE_GROUP --log-file logs.zip
```

### Performance Issues

Scale up:
```bash
az appservice plan update --name $APP_SERVICE_PLAN --resource-group $RESOURCE_GROUP --sku P1V2
```

## Security Best Practices

1. **Use Azure Key Vault** for secrets
2. **Enable HTTPS only**
3. **Configure authentication** (Azure AD)
4. **Set up private endpoints** for production
5. **Enable diagnostic logging**
6. **Regular security updates**

## Clean Up

```bash
# Delete all resources
az group delete --name $RESOURCE_GROUP --yes --no-wait
```
