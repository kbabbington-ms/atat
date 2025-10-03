"""
Tests for Azure Inventory Service
"""
import pytest
from unittest.mock import Mock, patch, AsyncMock
from app.services.azure_inventory import AzureInventoryService, get_inventory_service
from app.models.schemas import SubscriptionModel, ResourceModel


class TestAzureInventoryService:
    """Test Azure Inventory Service"""
    
    def test_get_inventory_service_singleton(self):
        """Test that get_inventory_service returns singleton instance"""
        service1 = get_inventory_service()
        service2 = get_inventory_service()
        assert service1 is service2
    
    @pytest.mark.asyncio
    @patch('app.services.azure_inventory.SubscriptionClient')
    async def test_get_subscriptions(self, mock_sub_client):
        """Test getting subscriptions"""
        # Setup mock
        mock_client_instance = Mock()
        mock_sub_client.return_value = mock_client_instance
        
        mock_subscription = Mock()
        mock_subscription.subscription_id = 'test-sub-id'
        mock_subscription.display_name = 'Test Subscription'
        mock_subscription.state.value = 'Enabled'
        mock_subscription.tenant_id = 'test-tenant-id'
        
        mock_client_instance.subscriptions.list.return_value = [mock_subscription]
        
        # Test
        service = AzureInventoryService()
        subscriptions = await service.get_subscriptions()
        
        assert len(subscriptions) == 1
        assert subscriptions[0].name == 'Test Subscription'
        assert subscriptions[0].subscription_id == 'test-sub-id'
        assert subscriptions[0].state == 'Enabled'
    
    @pytest.mark.asyncio
    @patch('app.services.azure_inventory.ResourceManagementClient')
    async def test_get_resources_by_subscription(self, mock_resource_client):
        """Test getting resources for a specific subscription"""
        # Setup mock
        mock_client_instance = Mock()
        mock_resource_client.return_value = mock_client_instance
        
        mock_resource = Mock()
        mock_resource.id = '/subscriptions/test-sub/resourceGroups/test-rg/providers/Microsoft.Compute/virtualMachines/test-vm'
        mock_resource.name = 'test-vm'
        mock_resource.type = 'Microsoft.Compute/virtualMachines'
        mock_resource.location = 'eastus'
        mock_resource.tags = {'env': 'test'}
        
        mock_client_instance.resources.list.return_value = [mock_resource]
        
        # Test
        service = AzureInventoryService()
        resources = await service.get_resources_by_subscription('test-sub-id')
        
        assert len(resources) == 1
        assert resources[0].name == 'test-vm'
        assert resources[0].type == 'Microsoft.Compute/virtualMachines'
        assert resources[0].location == 'eastus'
        assert resources[0].resource_group == 'test-rg'
    
    @pytest.mark.asyncio
    @patch('app.services.azure_inventory.ResourceGraphClient')
    @patch.object(AzureInventoryService, 'get_subscriptions')
    async def test_get_all_resources(self, mock_get_subs, mock_rg_client):
        """Test getting all resources using Resource Graph"""
        # Setup mocks
        mock_get_subs.return_value = [
            SubscriptionModel(
                id='test-sub-1',
                subscription_id='test-sub-1',
                name='Test Sub 1',
                state='Enabled'
            )
        ]
        
        mock_client_instance = Mock()
        mock_rg_client.return_value = mock_client_instance
        
        mock_response = Mock()
        mock_response.data = [
            {
                'id': '/subscriptions/test/resourceGroups/rg1/providers/Microsoft.Storage/storageAccounts/sa1',
                'name': 'sa1',
                'type': 'Microsoft.Storage/storageAccounts',
                'location': 'eastus',
                'resourceGroup': 'rg1',
                'subscriptionId': 'test-sub-1',
                'tags': {}
            }
        ]
        mock_client_instance.resources.return_value = mock_response
        
        # Test
        service = AzureInventoryService()
        resources = await service.get_all_resources()
        
        assert len(resources) == 1
        assert resources[0].name == 'sa1'
    
    @pytest.mark.asyncio
    @patch('app.services.azure_inventory.ResourceManagementClient')
    async def test_get_resource_groups(self, mock_resource_client):
        """Test getting resource groups"""
        # Setup mock
        mock_client_instance = Mock()
        mock_resource_client.return_value = mock_client_instance
        
        mock_rg = Mock()
        mock_rg.id = '/subscriptions/test-sub/resourceGroups/test-rg'
        mock_rg.name = 'test-rg'
        mock_rg.location = 'eastus'
        mock_rg.tags = {'env': 'test'}
        
        mock_client_instance.resource_groups.list.return_value = [mock_rg]
        mock_client_instance.resources.list_by_resource_group.return_value = [Mock(), Mock()]
        
        # Test
        service = AzureInventoryService()
        resource_groups = await service.get_resource_groups('test-sub-id')
        
        assert len(resource_groups) == 1
        assert resource_groups[0].name == 'test-rg'
        assert resource_groups[0].resource_count == 2


@pytest.mark.asyncio
@pytest.mark.skip(reason="Requires valid Azure credentials")
class TestInventoryIntegration:
    """Integration tests for inventory service"""
    
    async def test_real_get_subscriptions(self):
        """Test getting real subscriptions"""
        service = get_inventory_service()
        subscriptions = await service.get_subscriptions()
        
        assert isinstance(subscriptions, list)
        if subscriptions:
            assert isinstance(subscriptions[0], SubscriptionModel)
