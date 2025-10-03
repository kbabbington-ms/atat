"""
Azure Advisor Service
Handles fetching Azure Advisor recommendations
"""
from azure.mgmt.advisor import AdvisorManagementClient
from typing import List, Dict
import logging
from app.services.azure_auth import get_auth_service
from app.models.schemas import AdvisorRecommendation

logger = logging.getLogger(__name__)


class AzureAdvisorService:
    """
    Service for fetching Azure Advisor recommendations
    """
    
    def __init__(self):
        self.auth_service = get_auth_service()
        self.credential = self.auth_service.get_credential()
    
    async def get_recommendations(self, subscription_id: str) -> List[AdvisorRecommendation]:
        """
        Get Azure Advisor recommendations for a specific subscription
        
        Args:
            subscription_id: Azure subscription ID
        
        Returns:
            List of Advisor recommendations
        """
        try:
            advisor_client = AdvisorManagementClient(self.credential, subscription_id)
            recommendations = []
            
            for rec in advisor_client.recommendations.list():
                try:
                    recommendations.append(AdvisorRecommendation(
                        id=rec.id,
                        name=rec.name,
                        category=rec.category.value if rec.category else "Unknown",
                        impact=rec.impact.value if rec.impact else "Unknown",
                        risk=rec.risk.value if rec.risk else "None",
                        short_description=rec.short_description.problem if rec.short_description else "",
                        solution=rec.short_description.solution if rec.short_description else "",
                        impacted_resource=rec.impacted_value if rec.impacted_value else "",
                        resource_type=rec.impacted_field if rec.impacted_field else "",
                        last_updated=rec.last_updated.isoformat() if rec.last_updated else None,
                        subscription_id=subscription_id
                    ))
                except Exception as e:
                    logger.warning(f"Error processing recommendation {rec.id}: {str(e)}")
                    continue
            
            logger.info(f"Found {len(recommendations)} Advisor recommendations for subscription {subscription_id}")
            return recommendations
            
        except Exception as e:
            logger.error(f"Error getting Advisor recommendations for subscription {subscription_id}: {str(e)}")
            raise
    
    async def get_all_recommendations(self, subscription_ids: List[str]) -> List[AdvisorRecommendation]:
        """
        Get Advisor recommendations across multiple subscriptions
        
        Args:
            subscription_ids: List of Azure subscription IDs
        
        Returns:
            Combined list of recommendations from all subscriptions
        """
        all_recommendations = []
        
        for sub_id in subscription_ids:
            try:
                recommendations = await self.get_recommendations(sub_id)
                all_recommendations.extend(recommendations)
            except Exception as e:
                logger.warning(f"Error getting Advisor recommendations for subscription {sub_id}: {str(e)}")
                continue
        
        logger.info(f"Found {len(all_recommendations)} total Advisor recommendations")
        return all_recommendations
    
    def get_recommendations_summary(self, recommendations: List[AdvisorRecommendation]) -> Dict:
        """
        Generate summary statistics for Advisor recommendations
        
        Args:
            recommendations: List of Advisor recommendations
        
        Returns:
            Dictionary with summary statistics
        """
        summary = {
            "total": len(recommendations),
            "by_category": {},
            "by_impact": {},
            "by_risk": {}
        }
        
        for rec in recommendations:
            # Count by category
            category = rec.category
            summary["by_category"][category] = summary["by_category"].get(category, 0) + 1
            
            # Count by impact
            impact = rec.impact
            summary["by_impact"][impact] = summary["by_impact"].get(impact, 0) + 1
            
            # Count by risk
            risk = rec.risk
            summary["by_risk"][risk] = summary["by_risk"].get(risk, 0) + 1
        
        return summary


# Global instance
_advisor_service = None


def get_advisor_service() -> AzureAdvisorService:
    """
    Get singleton instance of AzureAdvisorService
    
    Returns:
        AzureAdvisorService instance
    """
    global _advisor_service
    if _advisor_service is None:
        _advisor_service = AzureAdvisorService()
    return _advisor_service
