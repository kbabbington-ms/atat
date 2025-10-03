"""
Azure Authentication Service
Handles authentication with Azure using various credential types
"""
from azure.identity import (
    DefaultAzureCredential,
    ClientSecretCredential,
    InteractiveBrowserCredential,
)
from azure.core.exceptions import ClientAuthenticationError
from azure.mgmt.subscription import SubscriptionClient
import logging
from typing import Optional
from app.config import get_settings

logger = logging.getLogger(__name__)
settings = get_settings()


class AzureAuthService:
    """
    Handles Azure authentication using multiple credential types
    """
    
    def __init__(self):
        self._credential = None
    
    def get_credential(self):
        """
        Get Azure credential for authentication
        
        Priority order:
        1. Service Principal (if configured in environment)
        2. DefaultAzureCredential (Azure CLI, Managed Identity, etc.)
        3. Interactive Browser (fallback for local development)
        
        Returns:
            Azure credential object
        
        Raises:
            ClientAuthenticationError: If all authentication methods fail
        """
        if self._credential:
            return self._credential
        
        # Try Service Principal first if configured
        if all([settings.azure_tenant_id, settings.azure_client_id, settings.azure_client_secret]):
            try:
                logger.info("Attempting authentication with Service Principal")
                self._credential = ClientSecretCredential(
                    tenant_id=settings.azure_tenant_id,
                    client_id=settings.azure_client_id,
                    client_secret=settings.azure_client_secret
                )
                # Test credential
                self._test_credential(self._credential)
                logger.info("Successfully authenticated with Service Principal")
                return self._credential
            except Exception as e:
                logger.warning(f"Service Principal authentication failed: {str(e)}")
        
        # Try DefaultAzureCredential (Azure CLI, Managed Identity, etc.)
        try:
            logger.info("Attempting authentication with DefaultAzureCredential")
            self._credential = DefaultAzureCredential()
            # Test credential
            self._test_credential(self._credential)
            logger.info("Successfully authenticated with DefaultAzureCredential")
            return self._credential
        except Exception as e:
            logger.warning(f"DefaultAzureCredential authentication failed: {str(e)}")
        
        # Fallback to interactive browser for local development
        try:
            logger.info("Attempting interactive browser authentication")
            self._credential = InteractiveBrowserCredential()
            self._test_credential(self._credential)
            logger.info("Successfully authenticated with Interactive Browser")
            return self._credential
        except Exception as e:
            logger.error(f"All authentication methods failed: {str(e)}")
            raise ClientAuthenticationError(
                "Failed to authenticate with Azure. Please ensure you have valid credentials configured."
            )
    
    def _test_credential(self, credential):
        """
        Test if credential is valid by attempting to list subscriptions
        
        Args:
            credential: Azure credential to test
        
        Raises:
            Exception: If credential test fails
        """
        subscription_client = SubscriptionClient(credential)
        # Force evaluation by getting first subscription
        next(subscription_client.subscriptions.list(), None)
    
    def test_authentication(self) -> tuple[bool, str]:
        """
        Test if authentication is working
        
        Returns:
            tuple: (success: bool, message: str)
        """
        try:
            credential = self.get_credential()
            subscription_client = SubscriptionClient(credential)
            
            # Get first subscription to verify access
            first_sub = next(subscription_client.subscriptions.list(), None)
            
            if first_sub:
                return True, f"Authentication successful. Access to subscription: {first_sub.display_name}"
            else:
                return True, "Authentication successful but no subscriptions found"
                
        except ClientAuthenticationError as e:
            return False, f"Authentication failed: {str(e)}"
        except Exception as e:
            return False, f"Unexpected error during authentication test: {str(e)}"
    
    def clear_credential(self):
        """Clear cached credential (useful for re-authentication)"""
        self._credential = None
        logger.info("Credential cache cleared")


# Global instance
_auth_service: Optional[AzureAuthService] = None


def get_auth_service() -> AzureAuthService:
    """
    Get singleton instance of AzureAuthService
    
    Returns:
        AzureAuthService instance
    """
    global _auth_service
    if _auth_service is None:
        _auth_service = AzureAuthService()
    return _auth_service
