"""
Azure Advisor API Routes
Endpoints for Azure Advisor recommendations
"""
from fastapi import APIRouter, HTTPException
from typing import List, Dict
import logging
from app.services.azure_advisor import get_advisor_service
from app.services.azure_inventory import get_inventory_service
from app.models.schemas import AdvisorRecommendation

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api/advisor", tags=["advisor"])


@router.get("/recommendations", response_model=Dict)
async def get_advisor_recommendations():
    """
    Get Azure Advisor recommendations across all subscriptions
    
    Returns:
        Dictionary with recommendations and summary statistics
    """
    try:
        inventory_service = get_inventory_service()
        advisor_service = get_advisor_service()
        
        # Get all enabled subscriptions
        subscriptions = await inventory_service.get_subscriptions()
        subscription_ids = [
            sub.subscription_id for sub in subscriptions 
            if sub.state == "Enabled"
        ]
        
        if not subscription_ids:
            return {"recommendations": [], "summary": {}}
        
        # Get recommendations
        recommendations = await advisor_service.get_all_recommendations(subscription_ids)
        summary = advisor_service.get_recommendations_summary(recommendations)
        
        return {
            "recommendations": recommendations,
            "summary": summary,
            "total": len(recommendations)
        }
        
    except Exception as e:
        logger.error(f"Error in get_advisor_recommendations endpoint: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/recommendations/subscription/{subscription_id}", response_model=List[AdvisorRecommendation])
async def get_advisor_recommendations_by_subscription(subscription_id: str):
    """
    Get Azure Advisor recommendations for a specific subscription
    
    Args:
        subscription_id: Azure subscription ID
    
    Returns:
        List of Advisor recommendations for the subscription
    """
    try:
        advisor_service = get_advisor_service()
        recommendations = await advisor_service.get_recommendations(subscription_id)
        return recommendations
        
    except Exception as e:
        logger.error(f"Error in get_advisor_recommendations_by_subscription endpoint: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))
