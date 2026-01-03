"""
Message System for Inter-Agent Communication
"""

from dataclasses import dataclass, field
from typing import Any, Optional, Dict
from datetime import datetime
from enum import Enum
import uuid


class MessageType(Enum):
    """Types of messages in the system"""
    REQUEST = "request"
    RESPONSE = "response"
    NOTIFICATION = "notification"
    ERROR = "error"
    COMMAND = "command"
    EVENT = "event"


class MessagePriority(Enum):
    """Message priority levels"""
    LOW = 1
    MEDIUM = 5
    HIGH = 10
    CRITICAL = 20


@dataclass
class Message:
    """
    Message object for inter-agent communication.
    Follows standardized format for all agent communications.
    """

    # Required fields
    from_agent: str
    to_agent: str
    message_type: MessageType
    payload: Any

    # Auto-generated fields
    message_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    timestamp: datetime = field(default_factory=datetime.utcnow)

    # Optional fields
    priority: MessagePriority = MessagePriority.MEDIUM
    campaign_id: Optional[str] = None
    task_id: Optional[str] = None
    parent_message_id: Optional[str] = None
    correlation_id: Optional[str] = None
    metadata: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        """Convert message to dictionary"""
        return {
            "message_id": self.message_id,
            "from_agent": self.from_agent,
            "to_agent": self.to_agent,
            "timestamp": self.timestamp.isoformat(),
            "priority": self.priority.value,
            "message_type": self.message_type.value,
            "payload": self.payload,
            "campaign_id": self.campaign_id,
            "task_id": self.task_id,
            "parent_message_id": self.parent_message_id,
            "correlation_id": self.correlation_id,
            "metadata": self.metadata
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Message':
        """Create message from dictionary"""
        return cls(
            message_id=data.get("message_id", str(uuid.uuid4())),
            from_agent=data["from_agent"],
            to_agent=data["to_agent"],
            timestamp=datetime.fromisoformat(data["timestamp"]) if isinstance(data.get("timestamp"), str) else data.get("timestamp", datetime.utcnow()),
            priority=MessagePriority(data.get("priority", 5)),
            message_type=MessageType(data["message_type"]),
            payload=data["payload"],
            campaign_id=data.get("campaign_id"),
            task_id=data.get("task_id"),
            parent_message_id=data.get("parent_message_id"),
            correlation_id=data.get("correlation_id"),
            metadata=data.get("metadata", {})
        )

    @classmethod
    def create_request(cls, from_agent: str, to_agent: str, payload: Any, **kwargs) -> 'Message':
        """Factory method to create request message"""
        return cls(
            from_agent=from_agent,
            to_agent=to_agent,
            message_type=MessageType.REQUEST,
            payload=payload,
            priority=kwargs.get("priority", MessagePriority.MEDIUM),
            campaign_id=kwargs.get("campaign_id"),
            task_id=kwargs.get("task_id"),
            correlation_id=kwargs.get("correlation_id"),
            metadata=kwargs.get("metadata", {})
        )

    @classmethod
    def create_response(cls, from_agent: str, to_agent: str, payload: Any,
                       parent_message_id: str, **kwargs) -> 'Message':
        """Factory method to create response message"""
        return cls(
            from_agent=from_agent,
            to_agent=to_agent,
            message_type=MessageType.RESPONSE,
            payload=payload,
            parent_message_id=parent_message_id,
            priority=kwargs.get("priority", MessagePriority.MEDIUM),
            campaign_id=kwargs.get("campaign_id"),
            task_id=kwargs.get("task_id"),
            correlation_id=kwargs.get("correlation_id"),
            metadata=kwargs.get("metadata", {})
        )

    @classmethod
    def create_error(cls, from_agent: str, to_agent: str, error: str,
                    parent_message_id: str = None, **kwargs) -> 'Message':
        """Factory method to create error message"""
        return cls(
            from_agent=from_agent,
            to_agent=to_agent,
            message_type=MessageType.ERROR,
            payload={"error": error},
            parent_message_id=parent_message_id,
            priority=MessagePriority.HIGH,
            campaign_id=kwargs.get("campaign_id"),
            task_id=kwargs.get("task_id"),
            correlation_id=kwargs.get("correlation_id"),
            metadata=kwargs.get("metadata", {})
        )

    @classmethod
    def create_notification(cls, from_agent: str, to_agent: str, notification: str, **kwargs) -> 'Message':
        """Factory method to create notification message"""
        return cls(
            from_agent=from_agent,
            to_agent=to_agent,
            message_type=MessageType.NOTIFICATION,
            payload={"notification": notification},
            priority=kwargs.get("priority", MessagePriority.LOW),
            campaign_id=kwargs.get("campaign_id"),
            task_id=kwargs.get("task_id"),
            correlation_id=kwargs.get("correlation_id"),
            metadata=kwargs.get("metadata", {})
        )

    def create_reply(self, from_agent: str, payload: Any) -> 'Message':
        """Create a reply to this message"""
        return Message(
            from_agent=from_agent,
            to_agent=self.from_agent,
            message_type=MessageType.RESPONSE,
            payload=payload,
            parent_message_id=self.message_id,
            campaign_id=self.campaign_id,
            task_id=self.task_id,
            correlation_id=self.correlation_id or self.message_id,
            priority=self.priority
        )

    def __repr__(self) -> str:
        return (
            f"<Message id={self.message_id[:8]}... "
            f"type={self.message_type.value} "
            f"from={self.from_agent} "
            f"to={self.to_agent}>"
        )
