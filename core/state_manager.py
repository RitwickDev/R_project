"""
State Management System
Handles campaign state persistence and transitions
"""

from typing import Dict, Any, List, Optional
from datetime import datetime, timedelta
from enum import Enum
import json
import logging

logger = logging.getLogger(__name__)


class CampaignStatus(Enum):
    """Campaign status states"""
    DRAFT = "draft"
    PENDING = "pending"
    ACTIVE = "active"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"


# Valid state transitions
STATE_TRANSITIONS = {
    CampaignStatus.DRAFT: [CampaignStatus.PENDING, CampaignStatus.CANCELLED],
    CampaignStatus.PENDING: [CampaignStatus.ACTIVE, CampaignStatus.FAILED, CampaignStatus.CANCELLED],
    CampaignStatus.ACTIVE: [CampaignStatus.COMPLETED, CampaignStatus.FAILED, CampaignStatus.CANCELLED],
    CampaignStatus.COMPLETED: [],
    CampaignStatus.FAILED: [CampaignStatus.PENDING],
    CampaignStatus.CANCELLED: []
}


class StateManager:
    """
    Manages campaign state with persistence and validation.
    In production, this would use Redis or similar state store.
    """

    def __init__(self, storage_backend: Optional[Any] = None):
        """
        Initialize state manager.

        Args:
            storage_backend: Storage backend (Redis, etc.). If None, uses in-memory dict.
        """
        self.storage = storage_backend
        self._memory_store: Dict[str, Dict[str, Any]] = {}
        logger.info("State Manager initialized")

    def create_campaign_state(self, campaign_id: str, initial_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Create initial campaign state.

        Args:
            campaign_id: Unique campaign identifier
            initial_data: Initial campaign data

        Returns:
            Created state
        """
        state = {
            "campaign_id": campaign_id,
            "status": CampaignStatus.DRAFT.value,
            "created_at": datetime.utcnow().isoformat(),
            "updated_at": datetime.utcnow().isoformat(),
            "context": initial_data.get("context", {}),
            "workflow": {
                "current_stage": "initialization",
                "completed_stages": [],
                "pending_stages": ["research", "content", "compliance", "design", "analytics"]
            },
            "results": {},
            "metadata": {
                "priority": initial_data.get("priority", "medium"),
                "retries": 0,
                "errors": []
            }
        }

        self._set_state(campaign_id, state)
        logger.info(f"Created state for campaign {campaign_id}")

        return state

    def get_state(self, campaign_id: str) -> Optional[Dict[str, Any]]:
        """
        Retrieve campaign state.

        Args:
            campaign_id: Campaign identifier

        Returns:
            Campaign state or None if not found
        """
        return self._get_state(campaign_id)

    def update_state(self, campaign_id: str, updates: Dict[str, Any]) -> Dict[str, Any]:
        """
        Update campaign state with partial updates.

        Args:
            campaign_id: Campaign identifier
            updates: Fields to update

        Returns:
            Updated state
        """
        state = self._get_state(campaign_id)

        if not state:
            raise ValueError(f"Campaign {campaign_id} not found")

        # Deep merge updates
        state = self._deep_merge(state, updates)
        state["updated_at"] = datetime.utcnow().isoformat()

        self._set_state(campaign_id, state)
        logger.debug(f"Updated state for campaign {campaign_id}")

        return state

    def transition_status(self, campaign_id: str, new_status: CampaignStatus) -> Dict[str, Any]:
        """
        Transition campaign to new status with validation.

        Args:
            campaign_id: Campaign identifier
            new_status: Target status

        Returns:
            Updated state

        Raises:
            ValueError: If transition is invalid
        """
        state = self._get_state(campaign_id)

        if not state:
            raise ValueError(f"Campaign {campaign_id} not found")

        current_status = CampaignStatus(state["status"])

        # Validate transition
        if new_status not in STATE_TRANSITIONS.get(current_status, []):
            raise ValueError(
                f"Invalid transition from {current_status.value} to {new_status.value}"
            )

        state["status"] = new_status.value
        state["updated_at"] = datetime.utcnow().isoformat()

        self._set_state(campaign_id, state)
        logger.info(f"Campaign {campaign_id} transitioned to {new_status.value}")

        return state

    def update_workflow_stage(self, campaign_id: str, stage: str, completed: bool = True) -> Dict[str, Any]:
        """
        Update workflow stage progress.

        Args:
            campaign_id: Campaign identifier
            stage: Stage name
            completed: Whether stage is completed

        Returns:
            Updated state
        """
        state = self._get_state(campaign_id)

        if not state:
            raise ValueError(f"Campaign {campaign_id} not found")

        workflow = state["workflow"]

        if completed:
            # Mark as completed
            if stage not in workflow["completed_stages"]:
                workflow["completed_stages"].append(stage)

            # Remove from pending
            if stage in workflow["pending_stages"]:
                workflow["pending_stages"].remove(stage)

            # Update current stage to next pending
            workflow["current_stage"] = workflow["pending_stages"][0] if workflow["pending_stages"] else "completed"

        else:
            # Mark as current
            workflow["current_stage"] = stage

        state["workflow"] = workflow
        state["updated_at"] = datetime.utcnow().isoformat()

        self._set_state(campaign_id, state)
        logger.debug(f"Updated workflow stage {stage} for campaign {campaign_id}")

        return state

    def add_result(self, campaign_id: str, agent_name: str, result: Any) -> Dict[str, Any]:
        """
        Add agent result to campaign state.

        Args:
            campaign_id: Campaign identifier
            agent_name: Name of agent that produced result
            result: Agent result data

        Returns:
            Updated state
        """
        state = self._get_state(campaign_id)

        if not state:
            raise ValueError(f"Campaign {campaign_id} not found")

        state["results"][agent_name] = {
            "data": result,
            "timestamp": datetime.utcnow().isoformat()
        }
        state["updated_at"] = datetime.utcnow().isoformat()

        self._set_state(campaign_id, state)
        logger.debug(f"Added result from {agent_name} for campaign {campaign_id}")

        return state

    def add_error(self, campaign_id: str, error: Dict[str, Any]) -> Dict[str, Any]:
        """
        Record error in campaign state.

        Args:
            campaign_id: Campaign identifier
            error: Error details

        Returns:
            Updated state
        """
        state = self._get_state(campaign_id)

        if not state:
            raise ValueError(f"Campaign {campaign_id} not found")

        error_entry = {
            "timestamp": datetime.utcnow().isoformat(),
            **error
        }

        state["metadata"]["errors"].append(error_entry)
        state["metadata"]["retries"] += 1
        state["updated_at"] = datetime.utcnow().isoformat()

        self._set_state(campaign_id, state)
        logger.warning(f"Recorded error for campaign {campaign_id}: {error.get('message', 'Unknown')}")

        return state

    def get_all_campaigns(self, status: Optional[CampaignStatus] = None) -> List[Dict[str, Any]]:
        """
        Get all campaigns, optionally filtered by status.

        Args:
            status: Filter by status

        Returns:
            List of campaign states
        """
        if self.storage:
            # Would implement storage-specific query
            campaigns = []
        else:
            campaigns = list(self._memory_store.values())

        if status:
            campaigns = [c for c in campaigns if c["status"] == status.value]

        return campaigns

    def delete_campaign(self, campaign_id: str) -> bool:
        """
        Delete campaign state.

        Args:
            campaign_id: Campaign identifier

        Returns:
            True if deleted, False if not found
        """
        if self.storage:
            # Would implement storage-specific delete
            return False
        else:
            if campaign_id in self._memory_store:
                del self._memory_store[campaign_id]
                logger.info(f"Deleted campaign {campaign_id}")
                return True
            return False

    def _get_state(self, campaign_id: str) -> Optional[Dict[str, Any]]:
        """Internal method to get state from storage"""
        if self.storage:
            # Would implement storage-specific get
            # For example, with Redis:
            # state_json = self.storage.get(f"campaign:{campaign_id}")
            # return json.loads(state_json) if state_json else None
            return None
        else:
            return self._memory_store.get(campaign_id)

    def _set_state(self, campaign_id: str, state: Dict[str, Any]):
        """Internal method to set state in storage"""
        if self.storage:
            # Would implement storage-specific set
            # For example, with Redis:
            # self.storage.setex(
            #     f"campaign:{campaign_id}",
            #     timedelta(days=30),
            #     json.dumps(state)
            # )
            pass
        else:
            self._memory_store[campaign_id] = state

    def _deep_merge(self, base: Dict, updates: Dict) -> Dict:
        """Deep merge two dictionaries"""
        result = base.copy()

        for key, value in updates.items():
            if key in result and isinstance(result[key], dict) and isinstance(value, dict):
                result[key] = self._deep_merge(result[key], value)
            else:
                result[key] = value

        return result

    def get_statistics(self) -> Dict[str, Any]:
        """
        Get state manager statistics.

        Returns:
            Statistics dictionary
        """
        all_campaigns = self.get_all_campaigns()

        status_counts = {}
        for status in CampaignStatus:
            status_counts[status.value] = len([
                c for c in all_campaigns if c["status"] == status.value
            ])

        return {
            "total_campaigns": len(all_campaigns),
            "status_breakdown": status_counts,
            "storage_type": "memory" if not self.storage else "external"
        }
