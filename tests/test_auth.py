"""
Tests for Azure Authentication Service
"""
import pytest
from unittest.mock import Mock, patch
from app.services.azure_auth import AzureAuthService, get_auth_service


class TestAzureAuthService:
    """Test Azure Authentication Service"""
    
    def test_get_auth_service_singleton(self):
        """Test that get_auth_service returns singleton instance"""
        service1 = get_auth_service()
        service2 = get_auth_service()
        assert service1 is service2
    
    @patch('app.services.azure_auth.ClientSecretCredential')
    @patch('app.services.azure_auth.settings')
    def test_get_credential_with_service_principal(self, mock_settings, mock_credential):
        """Test authentication with service principal"""
        # Setup
        mock_settings.azure_tenant_id = 'test-tenant'
        mock_settings.azure_client_id = 'test-client'
        mock_settings.azure_client_secret = 'test-secret'
        
        service = AzureAuthService()
        
        # Mock subscription client test
        with patch('app.services.azure_auth.SubscriptionClient') as mock_sub_client:
            mock_sub_instance = Mock()
            mock_sub_client.return_value = mock_sub_instance
            mock_sub_instance.subscriptions.list.return_value = iter([Mock()])
            
            credential = service.get_credential()
            
            assert credential is not None
            mock_credential.assert_called_once_with(
                tenant_id='test-tenant',
                client_id='test-client',
                client_secret='test-secret'
            )
    
    def test_test_authentication_success(self):
        """Test successful authentication check"""
        service = AzureAuthService()
        
        with patch.object(service, 'get_credential') as mock_get_cred, \
             patch('app.services.azure_auth.SubscriptionClient') as mock_sub_client:
            
            # Setup mocks
            mock_cred = Mock()
            mock_get_cred.return_value = mock_cred
            
            mock_sub_instance = Mock()
            mock_sub_client.return_value = mock_sub_instance
            mock_subscription = Mock()
            mock_subscription.display_name = 'Test Subscription'
            mock_sub_instance.subscriptions.list.return_value = iter([mock_subscription])
            
            # Test
            success, message = service.test_authentication()
            
            assert success is True
            assert 'Test Subscription' in message
    
    def test_clear_credential(self):
        """Test clearing credential cache"""
        service = AzureAuthService()
        service._credential = Mock()
        
        service.clear_credential()
        
        assert service._credential is None


@pytest.mark.asyncio
class TestAuthenticationIntegration:
    """Integration tests for authentication (requires Azure credentials)"""
    
    @pytest.mark.skip(reason="Requires valid Azure credentials")
    async def test_real_authentication(self):
        """Test authentication with real Azure credentials"""
        service = get_auth_service()
        success, message = service.test_authentication()
        
        assert success is True
        assert len(message) > 0
