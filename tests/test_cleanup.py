"""
Tests for Azure Cleanup Service
"""
import pytest
from unittest.mock import Mock, patch
from app.services.azure_cleanup import AzureCleanupService, get_cleanup_service


class TestAzureCleanupService:
    """Test Azure Cleanup Service"""
    
    def test_get_cleanup_service_singleton(self):
        """Test that get_cleanup_service returns singleton instance"""
        service1 = get_cleanup_service()
        service2 = get_cleanup_service()
        assert service1 is service2
    
    @pytest.mark.asyncio
    @patch('app.services.azure_cleanup.ResourceManagementClient')
    async def test_delete_resource_by_id_success(self, mock_resource_client):
        """Test successful resource deletion"""
        # Setup mock
        mock_client_instance = Mock()
        mock_resource_client.return_value = mock_client_instance
        
        mock_poller = Mock()
        mock_poller.wait.return_value = None
        mock_client_instance.resources.begin_delete_by_id.return_value = mock_poller
        
        # Test
        service = AzureCleanupService()
        resource_id = '/subscriptions/test-sub/resourceGroups/test-rg/providers/Microsoft.Storage/storageAccounts/testsa'
        
        success, message = await service.delete_resource_by_id(resource_id)
        
        assert success is True
        assert 'deleted successfully' in message.lower()
        mock_client_instance.resources.begin_delete_by_id.assert_called_once()
    
    @pytest.mark.asyncio
    async def test_delete_resource_by_id_invalid_format(self):
        """Test deletion with invalid resource ID"""
        service = AzureCleanupService()
        resource_id = 'invalid-resource-id'
        
        success, message = await service.delete_resource_by_id(resource_id)
        
        assert success is False
        assert 'Invalid resource ID' in message
    
    @pytest.mark.asyncio
    @patch('app.services.azure_cleanup.ResourceManagementClient')
    async def test_delete_resource_group_success(self, mock_resource_client):
        """Test successful resource group deletion"""
        # Setup mock
        mock_client_instance = Mock()
        mock_resource_client.return_value = mock_client_instance
        
        mock_client_instance.resource_groups.check_existence.return_value = True
        mock_poller = Mock()
        mock_poller.wait.return_value = None
        mock_client_instance.resource_groups.begin_delete.return_value = mock_poller
        
        # Test
        service = AzureCleanupService()
        success, message = await service.delete_resource_group('test-sub', 'test-rg')
        
        assert success is True
        assert 'deleted successfully' in message.lower()
        mock_client_instance.resource_groups.begin_delete.assert_called_once_with('test-rg')
    
    @pytest.mark.asyncio
    @patch('app.services.azure_cleanup.ResourceManagementClient')
    async def test_delete_resource_group_not_found(self, mock_resource_client):
        """Test deletion of non-existent resource group"""
        # Setup mock
        mock_client_instance = Mock()
        mock_resource_client.return_value = mock_client_instance
        mock_client_instance.resource_groups.check_existence.return_value = False
        
        # Test
        service = AzureCleanupService()
        success, message = await service.delete_resource_group('test-sub', 'non-existent-rg')
        
        assert success is False
        assert 'does not exist' in message.lower()
    
    @pytest.mark.asyncio
    @patch.object(AzureCleanupService, 'delete_resource_by_id')
    async def test_delete_multiple_resources(self, mock_delete):
        """Test deleting multiple resources"""
        # Setup mock
        mock_delete.side_effect = [
            (True, 'Resource 1 deleted'),
            (False, 'Resource 2 failed'),
            (True, 'Resource 3 deleted')
        ]
        
        # Test
        service = AzureCleanupService()
        resource_ids = ['res1', 'res2', 'res3']
        results = await service.delete_multiple_resources(resource_ids)
        
        assert len(results) == 3
        assert results[0]['success'] is True
        assert results[1]['success'] is False
        assert results[2]['success'] is True
    
    @pytest.mark.asyncio
    @patch('app.services.azure_cleanup.ResourceManagementClient')
    async def test_validate_resource_exists(self, mock_resource_client):
        """Test validating resource existence"""
        # Setup mock
        mock_client_instance = Mock()
        mock_resource_client.return_value = mock_client_instance
        mock_client_instance.resources.get_by_id.return_value = Mock()
        
        # Test
        service = AzureCleanupService()
        exists, message = await service.validate_resource_exists('test-sub', '/subscriptions/test/resource')
        
        assert exists is True
        assert 'exists' in message.lower()


@pytest.mark.skip(reason="Requires valid Azure credentials and test resources")
class TestCleanupIntegration:
    """Integration tests for cleanup service (dangerous - creates and deletes real resources)"""
    
    @pytest.mark.asyncio
    async def test_real_resource_deletion(self):
        """Test real resource deletion - USE WITH CAUTION"""
        # This test should only be run in a controlled test environment
        pass
