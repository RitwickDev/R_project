"""
Base Agent Class
Defines the interface and common functionality for all agents
"""

from abc import ABC, abstractmethod
from typing import Dict, Any, List, Optional
from enum import Enum
from datetime import datetime
import uuid
import asyncio
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class AgentCapability(Enum):
    """Agent capabilities"""
    CONTENT_GENERATION = "content_generation"
    RESEARCH = "research"
    ANALYTICS = "analytics"
    COMPLIANCE_CHECK = "compliance_check"
    DESIGN = "design"
    ORCHESTRATION = "orchestration"


class AgentStatus(Enum):
    """Agent execution status"""
    IDLE = "idle"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"
    RETRYING = "retrying"


class BaseAgent(ABC):
    """
    Base class for all AI agents in the system.
    Provides common functionality and enforces interface contract.
    """

    def __init__(self, agent_id: str = None, config: Dict[str, Any] = None):
        """
        Initialize base agent.

        Args:
            agent_id: Unique identifier for the agent
            config: Agent configuration parameters
        """
        self.agent_id = agent_id or str(uuid.uuid4())
        self.config = config or {}
        self.status = AgentStatus.IDLE
        self.created_at = datetime.utcnow()
        self.last_execution = None
        self.execution_count = 0
        self.error_count = 0
        self.performance_metrics = {
            "total_executions": 0,
            "successful_executions": 0,
            "failed_executions": 0,
            "average_execution_time": 0.0,
            "last_execution_time": 0.0
        }

        logger.info(f"Agent {self.agent_name} initialized with ID: {self.agent_id}")

    @property
    @abstractmethod
    def agent_name(self) -> str:
        """Return the agent's name"""
        pass

    @property
    @abstractmethod
    def capabilities(self) -> List[AgentCapability]:
        """Return list of agent capabilities"""
        pass

    @property
    @abstractmethod
    def version(self) -> str:
        """Return agent version"""
        pass

    @abstractmethod
    async def execute(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """
        Execute the agent's main function.

        Args:
            task: Task parameters and data

        Returns:
            Execution result
        """
        pass

    @abstractmethod
    async def validate_input(self, task: Dict[str, Any]) -> bool:
        """
        Validate input parameters.

        Args:
            task: Task to validate

        Returns:
            True if valid, False otherwise

        Raises:
            ValueError: If validation fails
        """
        pass

    async def process_task(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """
        Process task with error handling and metrics tracking.

        Args:
            task: Task to process

        Returns:
            Processing result
        """
        start_time = datetime.utcnow()
        self.status = AgentStatus.PROCESSING
        self.execution_count += 1

        try:
            # Validate input
            await self.validate_input(task)

            # Execute task
            logger.info(f"{self.agent_name} processing task: {task.get('task_type', 'unknown')}")
            result = await self.execute(task)

            # Update metrics
            self.status = AgentStatus.COMPLETED
            self.last_execution = datetime.utcnow()
            execution_time = (self.last_execution - start_time).total_seconds()

            self._update_metrics(success=True, execution_time=execution_time)

            logger.info(f"{self.agent_name} completed task in {execution_time:.2f}s")

            return {
                "status": "success",
                "agent_id": self.agent_id,
                "agent_name": self.agent_name,
                "result": result,
                "execution_time": execution_time,
                "timestamp": datetime.utcnow().isoformat()
            }

        except Exception as e:
            self.status = AgentStatus.FAILED
            self.error_count += 1
            execution_time = (datetime.utcnow() - start_time).total_seconds()

            self._update_metrics(success=False, execution_time=execution_time)

            logger.error(f"{self.agent_name} failed: {str(e)}")

            return {
                "status": "failed",
                "agent_id": self.agent_id,
                "agent_name": self.agent_name,
                "error": str(e),
                "error_type": type(e).__name__,
                "execution_time": execution_time,
                "timestamp": datetime.utcnow().isoformat()
            }

    def _update_metrics(self, success: bool, execution_time: float):
        """Update performance metrics"""
        self.performance_metrics["total_executions"] += 1

        if success:
            self.performance_metrics["successful_executions"] += 1
        else:
            self.performance_metrics["failed_executions"] += 1

        # Update average execution time
        total_time = (
            self.performance_metrics["average_execution_time"] *
            (self.performance_metrics["total_executions"] - 1)
        ) + execution_time

        self.performance_metrics["average_execution_time"] = (
            total_time / self.performance_metrics["total_executions"]
        )
        self.performance_metrics["last_execution_time"] = execution_time

    def get_status(self) -> Dict[str, Any]:
        """
        Get agent status and metrics.

        Returns:
            Status information
        """
        return {
            "agent_id": self.agent_id,
            "agent_name": self.agent_name,
            "status": self.status.value,
            "version": self.version,
            "capabilities": [cap.value for cap in self.capabilities],
            "created_at": self.created_at.isoformat(),
            "last_execution": self.last_execution.isoformat() if self.last_execution else None,
            "execution_count": self.execution_count,
            "error_count": self.error_count,
            "metrics": self.performance_metrics
        }

    def reset_metrics(self):
        """Reset performance metrics"""
        self.execution_count = 0
        self.error_count = 0
        self.performance_metrics = {
            "total_executions": 0,
            "successful_executions": 0,
            "failed_executions": 0,
            "average_execution_time": 0.0,
            "last_execution_time": 0.0
        }
        logger.info(f"{self.agent_name} metrics reset")

    async def health_check(self) -> bool:
        """
        Perform health check.

        Returns:
            True if healthy, False otherwise
        """
        try:
            # Basic health check - can be overridden by specific agents
            return self.status != AgentStatus.FAILED
        except Exception as e:
            logger.error(f"{self.agent_name} health check failed: {str(e)}")
            return False

    def __repr__(self) -> str:
        return f"<{self.agent_name} id={self.agent_id} status={self.status.value}>"


class RetryableAgent(BaseAgent):
    """
    Agent with built-in retry logic for failed operations
    """

    def __init__(self, agent_id: str = None, config: Dict[str, Any] = None):
        super().__init__(agent_id, config)
        self.max_retries = config.get('max_retries', 3)
        self.retry_delay = config.get('retry_delay', 2)  # seconds

    async def process_task_with_retry(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """
        Process task with automatic retry on failure.

        Args:
            task: Task to process

        Returns:
            Processing result
        """
        last_error = None

        for attempt in range(self.max_retries):
            try:
                if attempt > 0:
                    self.status = AgentStatus.RETRYING
                    logger.info(f"{self.agent_name} retry attempt {attempt + 1}/{self.max_retries}")
                    await asyncio.sleep(self.retry_delay * (2 ** attempt))  # Exponential backoff

                result = await self.process_task(task)

                if result["status"] == "success":
                    return result

                last_error = result.get("error", "Unknown error")

            except Exception as e:
                last_error = str(e)
                logger.warning(f"{self.agent_name} attempt {attempt + 1} failed: {last_error}")

                if attempt == self.max_retries - 1:
                    break

        # All retries exhausted
        return {
            "status": "failed",
            "agent_id": self.agent_id,
            "agent_name": self.agent_name,
            "error": f"Failed after {self.max_retries} attempts: {last_error}",
            "retries": self.max_retries,
            "timestamp": datetime.utcnow().isoformat()
        }
