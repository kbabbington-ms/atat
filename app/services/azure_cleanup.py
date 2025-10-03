"""
Azure Resource Cleanup Service
Handles safe deletion of resources and resource groups
"""
from azure.mgmt.resource import ResourceManagementClient
from typing import Tuple, List, Dict
import logging
from app.services.azure_auth import get_auth_service

logger = logging.getLogger(__name__)


class AzureCleanupService:
    """
    Service for safely deleting Azure resources and resource groups
    """
    
    def __init__(self):
        self.auth_service = get_auth_service()
        self.credential = self.auth_service.get_credential()
    
    async def delete_resource_by_id(
        self, 
        resource_id: str, 
        api_version: str = "2021-04-01"
    ) -> Tuple[bool, str]:
        """
        Delete a resource by its full resource ID
        
        Args:
            resource_id: Full Azure resource ID
            api_version: API version to use for deletion
        
        Returns:
            Tuple of (success: bool, message: str)
        """
        try:
            # Extract subscription ID from resource ID
            parts = resource_id.split('/')
            if len(parts) < 3 or parts[1] != 'subscriptions':
                return False, "Invalid resource ID format"
            
            subscription_id = parts[2]
            resource_client = ResourceManagementClient(self.credential, subscription_id)
            
            logger.info(f"Deleting resource: {resource_id}")
            
            # Start async deletion
            poller = resource_client.resources.begin_delete_by_id(resource_id, api_version)
            
            # Wait for completion
            poller.wait()
            
            logger.info(f"Successfully deleted resource: {resource_id}")
            return True, f"Resource deleted successfully: {resource_id}"
            
        except Exception as e:
            error_msg = f"Error deleting resource {resource_id}: {str(e)}"
            logger.error(error_msg)
            return False, error_msg
    
    async def delete_resource_group(
        self, 
        subscription_id: str, 
        resource_group_name: str
    ) -> Tuple[bool, str]:
        """
        Delete an entire resource group and all its resources
        
        Args:
            subscription_id: Azure subscription ID
            resource_group_name: Name of the resource group to delete
        
        Returns:
            Tuple of (success: bool, message: str)
        """
        try:
            resource_client = ResourceManagementClient(self.credential, subscription_id)
            
            # Check if resource group exists
            if not resource_client.resource_groups.check_existence(resource_group_name):
                return False, f"Resource group '{resource_group_name}' does not exist"
            
            logger.info(f"Deleting resource group: {resource_group_name} in subscription {subscription_id}")
            
            # Start async deletion (this deletes all resources within)
            poller = resource_client.resource_groups.begin_delete(resource_group_name)
            
            # Wait for completion
            poller.wait()
            
            logger.info(f"Successfully deleted resource group: {resource_group_name}")
            return True, f"Resource group '{resource_group_name}' and all its resources deleted successfully"
            
        except Exception as e:
            error_msg = f"Error deleting resource group {resource_group_name}: {str(e)}"
            logger.error(error_msg)
            return False, error_msg
    
    async def delete_multiple_resources(
        self, 
        resource_ids: List[str], 
        api_version: str = "2021-04-01"
    ) -> List[Dict]:
        """
        Delete multiple resources
        
        Args:
            resource_ids: List of full Azure resource IDs
            api_version: API version to use for deletion
        
        Returns:
            List of dictionaries with deletion results
        """
        results = []
        
        for resource_id in resource_ids:
            success, message = await self.delete_resource_by_id(resource_id, api_version)
            results.append({
                "resource_id": resource_id,
                "success": success,
                "message": message
            })
        
        successful = sum(1 for r in results if r["success"])
        logger.info(f"Deleted {successful} out of {len(resource_ids)} resources")
        
        return results
    
    async def validate_resource_exists(
        self, 
        subscription_id: str, 
        resource_id: str
    ) -> Tuple[bool, str]:
        """
        Validate if a resource exists before attempting deletion
        
        Args:
            subscription_id: Azure subscription ID
            resource_id: Full Azure resource ID
        
        Returns:
            Tuple of (exists: bool, message: str)
        """
        try:
            resource_client = ResourceManagementClient(self.credential, subscription_id)
            
            # Try to get the resource
            resource_client.resources.get_by_id(resource_id, "2021-04-01")
            return True, "Resource exists"
            
        except Exception as e:
            return False, f"Resource not found: {str(e)}"


# Global instance
_cleanup_service = None


def get_cleanup_service() -> AzureCleanupService:
    """
    Get singleton instance of AzureCleanupService
    
    Returns:
        AzureCleanupService instance
    """
    global _cleanup_service
    if _cleanup_service is None:
        _cleanup_service = AzureCleanupService()
    return _cleanup_service
