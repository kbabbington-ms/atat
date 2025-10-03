"""
Pydantic models for request/response validation
"""
from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime
from enum import Enum


class ResourceState(str, Enum):
    """Azure resource state enumeration"""
    ENABLED = "Enabled"
    DISABLED = "Disabled"
    SUCCEEDED = "Succeeded"
    FAILED = "Failed"


class ImpactLevel(str, Enum):
    """Advisor recommendation impact level"""
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"


class CategoryType(str, Enum):
    """Advisor recommendation category"""
    COST = "Cost"
    SECURITY = "Security"
    RELIABILITY = "Reliability"
    OPERATIONAL_EXCELLENCE = "OperationalExcellence"
    PERFORMANCE = "Performance"


class SubscriptionModel(BaseModel):
    """Azure subscription model"""
    id: str
    subscription_id: str
    name: str
    state: str
    tenant_id: Optional[str] = None


class ResourceModel(BaseModel):
    """Azure resource model"""
    id: str
    name: str
    type: str
    location: str
    resource_group: str
    subscription_id: str
    tags: Dict[str, str] = Field(default_factory=dict)
    properties: Optional[Dict[str, Any]] = None


class ResourceGroupModel(BaseModel):
    """Azure resource group model"""
    id: str
    name: str
    location: str
    subscription_id: str
    tags: Dict[str, str] = Field(default_factory=dict)
    resource_count: int = 0


class AdvisorRecommendation(BaseModel):
    """Azure Advisor recommendation model"""
    id: str
    name: str
    category: str
    impact: str
    risk: str
    short_description: str
    solution: str
    impacted_resource: str
    resource_type: str
    last_updated: Optional[str] = None
    subscription_id: str


class DefenderRecommendation(BaseModel):
    """Microsoft Defender recommendation model"""
    id: str
    name: str
    display_name: str
    status: str
    severity: str
    description: str
    remediation: str
    resource_details: str
    subscription_id: str


class TenantSummary(BaseModel):
    """Tenant summary statistics"""
    total_subscriptions: int
    enabled_subscriptions: int
    total_resources: int
    resources_by_type: Dict[str, int]
    resources_by_location: Dict[str, int]


class DeleteResourceRequest(BaseModel):
    """Request model for resource deletion"""
    resource_id: str
    api_version: str = "2021-04-01"


class DeleteResourceGroupRequest(BaseModel):
    """Request model for resource group deletion"""
    subscription_id: str
    resource_group_name: str
    confirm: bool = False


class ApiResponse(BaseModel):
    """Standard API response model"""
    success: bool
    message: Optional[str] = None
    data: Optional[Any] = None


class ErrorResponse(BaseModel):
    """Error response model"""
    success: bool = False
    error: str
    detail: Optional[str] = None
