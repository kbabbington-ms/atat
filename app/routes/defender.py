"""
Microsoft Defender API Routes
Endpoints for Defender security recommendations
"""
from fastapi import APIRouter, HTTPException
from typing import List, Dict
import logging
from app.services.azure_defender import get_defender_service
from app.services.azure_inventory import get_inventory_service
from app.models.schemas import DefenderRecommendation

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api/defender", tags=["defender"])


@router.get("/recommendations", response_model=Dict)
async def get_defender_recommendations():
    """
    Get Microsoft Defender recommendations across all subscriptions
    
    Returns:
        Dictionary with recommendations and summary statistics
    """
    try:
        inventory_service = get_inventory_service()
        defender_service = get_defender_service()
        
        # Get all enabled subscriptions
        subscriptions = await inventory_service.get_subscriptions()
        subscription_ids = [
            sub.subscription_id for sub in subscriptions 
            if sub.state == "Enabled"
        ]
        
        if not subscription_ids:
            return {"recommendations": [], "summary": {}}
        
        # Get recommendations
        recommendations = await defender_service.get_all_recommendations(subscription_ids)
        summary = defender_service.get_recommendations_summary(recommendations)
        
        return {
            "recommendations": recommendations,
            "summary": summary,
            "total": len(recommendations)
        }
        
    except Exception as e:
        logger.error(f"Error in get_defender_recommendations endpoint: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/recommendations/subscription/{subscription_id}", response_model=List[DefenderRecommendation])
async def get_defender_recommendations_by_subscription(subscription_id: str):
    """
    Get Microsoft Defender recommendations for a specific subscription
    
    Args:
        subscription_id: Azure subscription ID
    
    Returns:
        List of Defender recommendations for the subscription
    """
    try:
        defender_service = get_defender_service()
        recommendations = await defender_service.get_security_recommendations(subscription_id)
        return recommendations
        
    except Exception as e:
        logger.error(f"Error in get_defender_recommendations_by_subscription endpoint: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))
