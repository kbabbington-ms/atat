"""
Azure Resource Inventory Service
Handles fetching subscriptions, resources, and resource groups
"""
from azure.mgmt.subscription import SubscriptionClient
from azure.mgmt.resource import ResourceManagementClient
from azure.mgmt.resourcegraph import ResourceGraphClient
from azure.mgmt.resourcegraph.models import QueryRequest
from typing import List, Dict, Any
import logging
from app.services.azure_auth import get_auth_service
from app.models.schemas import (
    SubscriptionModel,
    ResourceModel,
    ResourceGroupModel,
    TenantSummary
)

logger = logging.getLogger(__name__)


class AzureInventoryService:
    """
    Service for inventorying Azure resources across subscriptions
    """
    
    def __init__(self):
        self.auth_service = get_auth_service()
        self.credential = self.auth_service.get_credential()
    
    async def get_subscriptions(self) -> List[SubscriptionModel]:
        """
        Get all subscriptions in the tenant
        
        Returns:
            List of subscription models
        """
        try:
            subscription_client = SubscriptionClient(self.credential)
            subscriptions = []
            
            for sub in subscription_client.subscriptions.list():
                subscriptions.append(SubscriptionModel(
                    id=sub.subscription_id,
                    subscription_id=sub.subscription_id,
                    name=sub.display_name,
                    state=sub.state.value if sub.state else "Unknown",
                    tenant_id=sub.tenant_id if hasattr(sub, 'tenant_id') else None
                ))
            
            logger.info(f"Found {len(subscriptions)} subscriptions")
            return subscriptions
            
        except Exception as e:
            logger.error(f"Error getting subscriptions: {str(e)}")
            raise
    
    async def get_resources_by_subscription(self, subscription_id: str) -> List[ResourceModel]:
        """
        Get all resources in a specific subscription
        
        Args:
            subscription_id: Azure subscription ID
        
        Returns:
            List of resource models
        """
        try:
            resource_client = ResourceManagementClient(self.credential, subscription_id)
            resources = []
            
            for resource in resource_client.resources.list():
                resources.append(ResourceModel(
                    id=resource.id,
                    name=resource.name,
                    type=resource.type,
                    location=resource.location,
                    resource_group=resource.id.split('/')[4] if len(resource.id.split('/')) > 4 else '',
                    subscription_id=subscription_id,
                    tags=resource.tags or {},
                    properties=None  # Can be expanded if needed
                ))
            
            logger.info(f"Found {len(resources)} resources in subscription {subscription_id}")
            return resources
            
        except Exception as e:
            logger.error(f"Error getting resources for subscription {subscription_id}: {str(e)}")
            raise
    
    async def get_all_resources(self) -> List[ResourceModel]:
        """
        Get all resources across all subscriptions using Resource Graph API
        
        Returns:
            List of resource models
        """
        try:
            subscriptions = await self.get_subscriptions()
            enabled_subscriptions = [
                sub.subscription_id for sub in subscriptions 
                if sub.state == "Enabled"
            ]
            
            if not enabled_subscriptions:
                logger.warning("No enabled subscriptions found")
                return []
            
            resource_graph_client = ResourceGraphClient(self.credential)
            
            # KQL query to get all resources
            query = """
            Resources
            | project id, name, type, location, resourceGroup, subscriptionId, tags
            | order by name asc
            """
            
            query_request = QueryRequest(
                subscriptions=enabled_subscriptions,
                query=query
            )
            
            response = resource_graph_client.resources(query_request)
            
            resources = []
            for row in response.data:
                resources.append(ResourceModel(
                    id=row.get('id', ''),
                    name=row.get('name', ''),
                    type=row.get('type', ''),
                    location=row.get('location', ''),
                    resource_group=row.get('resourceGroup', ''),
                    subscription_id=row.get('subscriptionId', ''),
                    tags=row.get('tags', {})
                ))
            
            logger.info(f"Found {len(resources)} total resources across all subscriptions")
            return resources
            
        except Exception as e:
            logger.error(f"Error getting all resources: {str(e)}")
            raise
    
    async def get_resource_groups(self, subscription_id: str) -> List[ResourceGroupModel]:
        """
        Get all resource groups in a subscription
        
        Args:
            subscription_id: Azure subscription ID
        
        Returns:
            List of resource group models
        """
        try:
            resource_client = ResourceManagementClient(self.credential, subscription_id)
            resource_groups = []
            
            for rg in resource_client.resource_groups.list():
                # Count resources in the resource group
                try:
                    resource_count = sum(
                        1 for _ in resource_client.resources.list_by_resource_group(rg.name)
                    )
                except:
                    resource_count = 0
                
                resource_groups.append(ResourceGroupModel(
                    id=rg.id,
                    name=rg.name,
                    location=rg.location,
                    subscription_id=subscription_id,
                    tags=rg.tags or {},
                    resource_count=resource_count
                ))
            
            logger.info(f"Found {len(resource_groups)} resource groups in subscription {subscription_id}")
            return resource_groups
            
        except Exception as e:
            logger.error(f"Error getting resource groups for subscription {subscription_id}: {str(e)}")
            raise
    
    async def get_tenant_summary(self) -> TenantSummary:
        """
        Get summary statistics for the entire tenant
        
        Returns:
            TenantSummary model with aggregated statistics
        """
        try:
            subscriptions = await self.get_subscriptions()
            
            total_resources = 0
            resources_by_type: Dict[str, int] = {}
            resources_by_location: Dict[str, int] = {}
            
            enabled_subscriptions = [sub for sub in subscriptions if sub.state == "Enabled"]
            
            for sub in enabled_subscriptions:
                try:
                    resources = await self.get_resources_by_subscription(sub.subscription_id)
                    total_resources += len(resources)
                    
                    for resource in resources:
                        # Count by type
                        resources_by_type[resource.type] = resources_by_type.get(resource.type, 0) + 1
                        
                        # Count by location
                        resources_by_location[resource.location] = resources_by_location.get(resource.location, 0) + 1
                        
                except Exception as e:
                    logger.warning(f"Error processing subscription {sub.subscription_id}: {str(e)}")
            
            summary = TenantSummary(
                total_subscriptions=len(subscriptions),
                enabled_subscriptions=len(enabled_subscriptions),
                total_resources=total_resources,
                resources_by_type=resources_by_type,
                resources_by_location=resources_by_location
            )
            
            logger.info(f"Generated tenant summary: {total_resources} resources across {len(enabled_subscriptions)} subscriptions")
            return summary
            
        except Exception as e:
            logger.error(f"Error generating tenant summary: {str(e)}")
            raise


# Global instance
_inventory_service = None


def get_inventory_service() -> AzureInventoryService:
    """
    Get singleton instance of AzureInventoryService
    
    Returns:
        AzureInventoryService instance
    """
    global _inventory_service
    if _inventory_service is None:
        _inventory_service = AzureInventoryService()
    return _inventory_service
