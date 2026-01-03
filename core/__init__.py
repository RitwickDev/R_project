"""
Core module for AI Agent System
Contains base classes and interfaces for all agents
"""

from .base_agent import BaseAgent, AgentCapability
from .message import Message, MessageType
from .state_manager import StateManager, CampaignStatus

__all__ = [
    'BaseAgent',
    'AgentCapability',
    'Message',
    'MessageType',
    'StateManager',
    'CampaignStatus'
]
