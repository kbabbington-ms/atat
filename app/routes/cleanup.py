"""
Resource Cleanup API Routes
Endpoints for deleting resources and resource groups
"""
from fastapi import APIRouter, HTTPException, BackgroundTasks
from typing import Dict
import logging
from app.services.azure_cleanup import get_cleanup_service
from app.models.schemas import (
    DeleteResourceRequest,
    DeleteResourceGroupRequest,
    ApiResponse
)
from app.config import get_settings

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api/cleanup", tags=["cleanup"])
settings = get_settings()


@router.post("/resource", response_model=ApiResponse)
async def delete_resource(request: DeleteResourceRequest):
    """
    Delete a specific Azure resource
    
    Args:
        request: Delete resource request with resource ID and API version
    
    Returns:
        API response with success status and message
    """
    if not settings.enable_resource_deletion:
        raise HTTPException(
            status_code=403, 
            detail="Resource deletion is disabled in configuration"
        )
    
    try:
        cleanup_service = get_cleanup_service()
        success, message = await cleanup_service.delete_resource_by_id(
            request.resource_id,
            request.api_version
        )
        
        return ApiResponse(
            success=success,
            message=message,
            data={"resource_id": request.resource_id}
        )
        
    except Exception as e:
        logger.error(f"Error in delete_resource endpoint: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/resource-group", response_model=ApiResponse)
async def delete_resource_group(request: DeleteResourceGroupRequest):
    """
    Delete an entire resource group and all its resources
    
    Args:
        request: Delete resource group request with subscription ID and RG name
    
    Returns:
        API response with success status and message
    """
    if not settings.enable_resource_deletion:
        raise HTTPException(
            status_code=403, 
            detail="Resource deletion is disabled in configuration"
        )
    
    if not request.confirm:
        raise HTTPException(
            status_code=400, 
            detail="Confirmation required for resource group deletion"
        )
    
    try:
        cleanup_service = get_cleanup_service()
        success, message = await cleanup_service.delete_resource_group(
            request.subscription_id,
            request.resource_group_name
        )
        
        return ApiResponse(
            success=success,
            message=message,
            data={
                "subscription_id": request.subscription_id,
                "resource_group": request.resource_group_name
            }
        )
        
    except Exception as e:
        logger.error(f"Error in delete_resource_group endpoint: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/validate/{subscription_id}")
async def validate_resource(subscription_id: str, resource_id: str):
    """
    Validate if a resource exists before attempting deletion
    
    Args:
        subscription_id: Azure subscription ID
        resource_id: Full Azure resource ID
    
    Returns:
        Validation result
    """
    try:
        cleanup_service = get_cleanup_service()
        exists, message = await cleanup_service.validate_resource_exists(
            subscription_id,
            resource_id
        )
        
        return ApiResponse(
            success=exists,
            message=message,
            data={"exists": exists}
        )
        
    except Exception as e:
        logger.error(f"Error in validate_resource endpoint: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))
