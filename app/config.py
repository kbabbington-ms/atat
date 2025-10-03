"""
Application configuration management using Pydantic Settings
"""
from pydantic_settings import BaseSettings
from typing import List, Optional
from functools import lru_cache


class Settings(BaseSettings):
    """Application settings loaded from environment variables"""
    
    # Azure Configuration
    azure_tenant_id: Optional[str] = None
    azure_client_id: Optional[str] = None
    azure_client_secret: Optional[str] = None
    azure_subscription_ids: str = ""
    max_concurrent_requests: int = 10
    
    # Application Configuration
    app_name: str = "Azure Tenant Audit"
    app_version: str = "1.0.0"
    debug: bool = False
    log_level: str = "INFO"
    
    # Server Configuration
    host: str = "0.0.0.0"
    port: int = 8000
    
    # Security
    secret_key: str = "change-me-in-production"
    cors_origins: str = "http://localhost:3000,http://localhost:8000"
    
    # Export Configuration
    export_path: str = "./exports"
    report_retention_days: int = 30
    
    # Feature Flags
    enable_resource_deletion: bool = True
    enable_advisor: bool = True
    enable_defender: bool = True
    
    class Config:
        env_file = ".env"
        case_sensitive = False
    
    @property
    def cors_origins_list(self) -> List[str]:
        """Parse CORS origins into a list"""
        return [origin.strip() for origin in self.cors_origins.split(",")]
    
    @property
    def subscription_ids_list(self) -> List[str]:
        """Parse subscription IDs into a list"""
        if not self.azure_subscription_ids:
            return []
        return [sub_id.strip() for sub_id in self.azure_subscription_ids.split(",")]


@lru_cache()
def get_settings() -> Settings:
    """Get cached settings instance"""
    return Settings()
