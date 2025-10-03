"""
Microsoft Defender for Cloud Service
Handles fetching security recommendations and alerts
"""
from azure.mgmt.security import SecurityCenter
from typing import List, Dict
import logging
from app.services.azure_auth import get_auth_service
from app.models.schemas import DefenderRecommendation

logger = logging.getLogger(__name__)


class AzureDefenderService:
    """
    Service for fetching Microsoft Defender for Cloud recommendations and alerts
    """
    
    def __init__(self):
        self.auth_service = get_auth_service()
        self.credential = self.auth_service.get_credential()
    
    async def get_security_recommendations(self, subscription_id: str) -> List[DefenderRecommendation]:
        """
        Get Defender security recommendations for a specific subscription
        
        Args:
            subscription_id: Azure subscription ID
        
        Returns:
            List of Defender recommendations
        """
        try:
            security_client = SecurityCenter(self.credential, subscription_id, "")
            recommendations = []
            
            for rec in security_client.assessments.list():
                try:
                    # Extract recommendation details
                    display_name = getattr(rec, 'display_name', rec.name)
                    status_code = rec.status.code if rec.status else "Unknown"
                    severity = getattr(rec.status, 'severity', 'Unknown') if rec.status else "Unknown"
                    description = getattr(rec.status, 'description', '') if rec.status else ""
                    remediation = getattr(rec, 'remediation', '') if hasattr(rec, 'remediation') else ""
                    resource_details = rec.resource_details.id if rec.resource_details else ""
                    
                    recommendations.append(DefenderRecommendation(
                        id=rec.id,
                        name=rec.name,
                        display_name=display_name,
                        status=status_code,
                        severity=severity,
                        description=description,
                        remediation=str(remediation),
                        resource_details=resource_details,
                        subscription_id=subscription_id
                    ))
                except Exception as e:
                    logger.warning(f"Error processing Defender recommendation {rec.id}: {str(e)}")
                    continue
            
            logger.info(f"Found {len(recommendations)} Defender recommendations for subscription {subscription_id}")
            return recommendations
            
        except Exception as e:
            logger.error(f"Error getting Defender recommendations for subscription {subscription_id}: {str(e)}")
            raise
    
    async def get_all_recommendations(self, subscription_ids: List[str]) -> List[DefenderRecommendation]:
        """
        Get Defender security recommendations across multiple subscriptions
        
        Args:
            subscription_ids: List of Azure subscription IDs
        
        Returns:
            Combined list of recommendations from all subscriptions
        """
        all_recommendations = []
        
        for sub_id in subscription_ids:
            try:
                recommendations = await self.get_security_recommendations(sub_id)
                all_recommendations.extend(recommendations)
            except Exception as e:
                logger.warning(f"Error getting Defender recommendations for subscription {sub_id}: {str(e)}")
                continue
        
        logger.info(f"Found {len(all_recommendations)} total Defender recommendations")
        return all_recommendations
    
    def get_recommendations_summary(self, recommendations: List[DefenderRecommendation]) -> Dict:
        """
        Generate summary statistics for Defender recommendations
        
        Args:
            recommendations: List of Defender recommendations
        
        Returns:
            Dictionary with summary statistics
        """
        summary = {
            "total": len(recommendations),
            "by_status": {},
            "by_severity": {}
        }
        
        for rec in recommendations:
            # Count by status
            status = rec.status
            summary["by_status"][status] = summary["by_status"].get(status, 0) + 1
            
            # Count by severity
            severity = rec.severity
            summary["by_severity"][severity] = summary["by_severity"].get(severity, 0) + 1
        
        return summary


# Global instance
_defender_service = None


def get_defender_service() -> AzureDefenderService:
    """
    Get singleton instance of AzureDefenderService
    
    Returns:
        AzureDefenderService instance
    """
    global _defender_service
    if _defender_service is None:
        _defender_service = AzureDefenderService()
    return _defender_service
