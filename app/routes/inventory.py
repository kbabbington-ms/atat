"""
Inventory API Routes
Endpoints for subscriptions, resources, and resource groups
"""
from fastapi import APIRouter, HTTPException
from typing import List
import logging
from app.services.azure_inventory import get_inventory_service
from app.models.schemas import (
    SubscriptionModel,
    ResourceModel,
    ResourceGroupModel,
    TenantSummary,
    ApiResponse
)

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api/inventory", tags=["inventory"])


@router.get("/subscriptions", response_model=List[SubscriptionModel])
async def get_subscriptions():
    """
    Get all Azure subscriptions in the tenant
    
    Returns:
        List of subscriptions
    """
    try:
        inventory_service = get_inventory_service()
        subscriptions = await inventory_service.get_subscriptions()
        return subscriptions
    except Exception as e:
        logger.error(f"Error in get_subscriptions endpoint: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/resources", response_model=List[ResourceModel])
async def get_all_resources():
    """
    Get all resources across all subscriptions
    
    Returns:
        List of all resources
    """
    try:
        inventory_service = get_inventory_service()
        resources = await inventory_service.get_all_resources()
        return resources
    except Exception as e:
        logger.error(f"Error in get_all_resources endpoint: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/resources/subscription/{subscription_id}", response_model=List[ResourceModel])
async def get_resources_by_subscription(subscription_id: str):
    """
    Get all resources in a specific subscription
    
    Args:
        subscription_id: Azure subscription ID
    
    Returns:
        List of resources in the subscription
    """
    try:
        inventory_service = get_inventory_service()
        resources = await inventory_service.get_resources_by_subscription(subscription_id)
        return resources
    except Exception as e:
        logger.error(f"Error in get_resources_by_subscription endpoint: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/resource-groups/{subscription_id}", response_model=List[ResourceGroupModel])
async def get_resource_groups(subscription_id: str):
    """
    Get all resource groups in a subscription
    
    Args:
        subscription_id: Azure subscription ID
    
    Returns:
        List of resource groups
    """
    try:
        inventory_service = get_inventory_service()
        resource_groups = await inventory_service.get_resource_groups(subscription_id)
        return resource_groups
    except Exception as e:
        logger.error(f"Error in get_resource_groups endpoint: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/summary", response_model=TenantSummary)
async def get_tenant_summary():
    """
    Get summary statistics for the entire tenant
    
    Returns:
        Tenant summary with aggregated statistics
    """
    try:
        inventory_service = get_inventory_service()
        summary = await inventory_service.get_tenant_summary()
        return summary
    except Exception as e:
        logger.error(f"Error in get_tenant_summary endpoint: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))
