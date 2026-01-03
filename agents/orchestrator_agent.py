"""
Orchestrator Agent
Central coordinator that manages workflow, delegates tasks, and maintains system state
"""

from typing import Dict, Any, List, Optional
import asyncio
import logging
from datetime import datetime

import sys
sys.path.append('..')

from core.base_agent import BaseAgent, AgentCapability, AgentStatus
from core.message import Message, MessageType, MessagePriority
from core.state_manager import StateManager, CampaignStatus
import uuid

logger = logging.getLogger(__name__)


class OrchestratorAgent(BaseAgent):
    """
    Orchestrator Agent - Central coordinator for all agents.

    Responsibilities:
    - Task delegation to specialized agents
    - Workflow coordination
    - State management
    - Error handling and recovery
    - Result aggregation
    """

    def __init__(self, agent_id: str = None, config: Dict[str, Any] = None):
        super().__init__(agent_id, config)
        self.state_manager = StateManager()
        self.registered_agents = {}
        self.message_queue = []

        logger.info(f"Orchestrator Agent {self.agent_id} initialized")

    @property
    def agent_name(self) -> str:
        return "OrchestratorAgent"

    @property
    def capabilities(self) -> List[AgentCapability]:
        return [AgentCapability.ORCHESTRATION]

    @property
    def version(self) -> str:
        return "1.0.0"

    def register_agent(self, agent_name: str, agent_instance: BaseAgent):
        """
        Register a specialized agent with the orchestrator.

        Args:
            agent_name: Name/type of agent
            agent_instance: Agent instance
        """
        self.registered_agents[agent_name] = agent_instance
        logger.info(f"Registered agent: {agent_name}")

    async def validate_input(self, task: Dict[str, Any]) -> bool:
        """Validate orchestrator input"""
        required_fields = ['task_type']

        for field in required_fields:
            if field not in task:
                raise ValueError(f"Missing required field: {field}")

        return True

    async def execute(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """
        Execute orchestration task.

        Args:
            task: Task with type and parameters

        Returns:
            Orchestration result
        """
        task_type = task.get('task_type')

        if task_type == 'campaign_creation':
            return await self.create_campaign(task)
        elif task_type == 'content_generation':
            return await self.generate_content_workflow(task)
        elif task_type == 'analytics':
            return await self.run_analytics(task)
        elif task_type == 'compliance_check':
            return await self.check_compliance(task)
        else:
            raise ValueError(f"Unknown task type: {task_type}")

    async def create_campaign(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """
        Orchestrate full campaign creation workflow.

        Workflow:
        1. Create campaign state
        2. Research phase (market + competitor + influencer)
        3. Content generation
        4. Compliance check
        5. Design creation
        6. Analytics prediction

        Args:
            task: Campaign creation parameters

        Returns:
            Complete campaign result
        """
        campaign_id = str(uuid.uuid4())

        logger.info(f"Starting campaign creation: {campaign_id}")

        # Step 1: Create initial state
        campaign_state = self.state_manager.create_campaign_state(
            campaign_id,
            {
                "context": {
                    "brand": task.get("brand_name"),
                    "objectives": task.get("objectives", []),
                    "target_audience": task.get("target_audience", {}),
                    "budget": task.get("budget")
                },
                "priority": task.get("priority", "medium")
            }
        )

        try:
            # Step 2: Research phase (parallel execution)
            logger.info(f"Campaign {campaign_id}: Starting research phase")
            self.state_manager.update_workflow_stage(campaign_id, "research", completed=False)

            research_results = await self._execute_research_phase(campaign_id, task)
            self.state_manager.add_result(campaign_id, "research", research_results)
            self.state_manager.update_workflow_stage(campaign_id, "research", completed=True)

            # Step 3: Content generation
            logger.info(f"Campaign {campaign_id}: Starting content generation")
            self.state_manager.update_workflow_stage(campaign_id, "content", completed=False)

            content_task = {
                "campaign_id": campaign_id,
                "content_type": "post",
                "platform": task.get("platform", "instagram"),
                "brand_guidelines": task.get("brand_guidelines", {}),
                "target_audience": task.get("target_audience", {}),
                "campaign_objective": task.get("objectives", ["engagement"])[0],
                "research_context": research_results
            }

            content_result = await self._delegate_to_agent("content", content_task)
            self.state_manager.add_result(campaign_id, "content", content_result)
            self.state_manager.update_workflow_stage(campaign_id, "content", completed=True)

            # Step 4: Compliance check
            logger.info(f"Campaign {campaign_id}: Checking compliance")
            self.state_manager.update_workflow_stage(campaign_id, "compliance", completed=False)

            compliance_task = {
                "campaign_id": campaign_id,
                "compliance_check_type": "full",
                "content": content_result.get("result", {}).get("content", {}),
                "platform": task.get("platform", "instagram")
            }

            compliance_result = await self._delegate_to_agent("compliance", compliance_task)

            # Handle compliance failure
            if not compliance_result.get("result", {}).get("approved", False):
                logger.warning(f"Campaign {campaign_id}: Compliance check failed")

                # Retry content generation with compliance feedback
                content_task["compliance_feedback"] = compliance_result.get("result", {}).get("violations", [])
                content_result = await self._delegate_to_agent("content", content_task)

                # Re-check compliance
                compliance_task["content"] = content_result.get("result", {}).get("content", {})
                compliance_result = await self._delegate_to_agent("compliance", compliance_task)

            self.state_manager.add_result(campaign_id, "compliance", compliance_result)
            self.state_manager.update_workflow_stage(campaign_id, "compliance", completed=True)

            # Step 5: Design creation
            logger.info(f"Campaign {campaign_id}: Creating designs")
            self.state_manager.update_workflow_stage(campaign_id, "design", completed=False)

            design_task = {
                "campaign_id": campaign_id,
                "design_type": "social_post",
                "platform": task.get("platform", "instagram"),
                "content": content_result.get("result", {}).get("content", {}),
                "brand_assets": task.get("brand_assets", {})
            }

            design_result = await self._delegate_to_agent("design", design_task)
            self.state_manager.add_result(campaign_id, "design", design_result)
            self.state_manager.update_workflow_stage(campaign_id, "design", completed=True)

            # Step 6: Analytics prediction
            logger.info(f"Campaign {campaign_id}: Running analytics")
            self.state_manager.update_workflow_stage(campaign_id, "analytics", completed=False)

            analytics_task = {
                "campaign_id": campaign_id,
                "analysis_type": "prediction",
                "content": content_result.get("result", {}).get("content", {}),
                "design": design_result.get("result", {}),
                "target_audience": task.get("target_audience", {})
            }

            analytics_result = await self._delegate_to_agent("analytics", analytics_task)
            self.state_manager.add_result(campaign_id, "analytics", analytics_result)
            self.state_manager.update_workflow_stage(campaign_id, "analytics", completed=True)

            # Mark campaign as active
            self.state_manager.transition_status(campaign_id, CampaignStatus.ACTIVE)

            logger.info(f"Campaign {campaign_id}: Creation completed successfully")

            # Return final campaign package
            final_state = self.state_manager.get_state(campaign_id)

            return {
                "campaign_id": campaign_id,
                "status": "completed",
                "campaign_state": final_state,
                "deliverables": {
                    "research": research_results,
                    "content": content_result.get("result"),
                    "design": design_result.get("result"),
                    "compliance": compliance_result.get("result"),
                    "analytics": analytics_result.get("result")
                }
            }

        except Exception as e:
            logger.error(f"Campaign {campaign_id} failed: {str(e)}")
            self.state_manager.transition_status(campaign_id, CampaignStatus.FAILED)
            self.state_manager.add_error(campaign_id, {
                "stage": self.state_manager.get_state(campaign_id)["workflow"]["current_stage"],
                "message": str(e),
                "type": type(e).__name__
            })

            raise

    async def _execute_research_phase(self, campaign_id: str, task: Dict[str, Any]) -> Dict[str, Any]:
        """
        Execute research phase with parallel execution.

        Args:
            campaign_id: Campaign identifier
            task: Task parameters

        Returns:
            Aggregated research results
        """
        research_tasks = {
            "market": {
                "campaign_id": campaign_id,
                "research_type": "market",
                "scope": {
                    "industry": task.get("industry", "general"),
                    "geography": ["India"],
                    "time_period": "last_3_months"
                }
            },
            "competitor": {
                "campaign_id": campaign_id,
                "research_type": "competitor",
                "scope": {
                    "industry": task.get("industry", "general"),
                    "competitors": task.get("competitors", [])
                }
            },
            "influencer": {
                "campaign_id": campaign_id,
                "research_type": "influencer",
                "parameters": {
                    "platforms": [task.get("platform", "instagram")],
                    "target_audience": task.get("target_audience", {})
                }
            }
        }

        # Execute research tasks in parallel
        research_results = await asyncio.gather(
            self._delegate_to_agent("research", research_tasks["market"]),
            self._delegate_to_agent("research", research_tasks["competitor"]),
            self._delegate_to_agent("research", research_tasks["influencer"]),
            return_exceptions=True
        )

        # Aggregate results
        return {
            "market": research_results[0].get("result") if not isinstance(research_results[0], Exception) else None,
            "competitor": research_results[1].get("result") if not isinstance(research_results[1], Exception) else None,
            "influencer": research_results[2].get("result") if not isinstance(research_results[2], Exception) else None
        }

    async def _delegate_to_agent(self, agent_name: str, task: Dict[str, Any]) -> Dict[str, Any]:
        """
        Delegate task to specialized agent.

        Args:
            agent_name: Name of agent to delegate to
            task: Task parameters

        Returns:
            Agent execution result
        """
        agent = self.registered_agents.get(agent_name)

        if not agent:
            raise ValueError(f"Agent not registered: {agent_name}")

        logger.debug(f"Delegating task to {agent_name}")

        # Execute agent task
        result = await agent.process_task(task)

        return result

    async def generate_content_workflow(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """
        Orchestrate content generation workflow.

        Args:
            task: Content generation parameters

        Returns:
            Generated content
        """
        logger.info("Starting content generation workflow")

        # Generate content
        content_result = await self._delegate_to_agent("content", task)

        # Check compliance
        compliance_task = {
            "compliance_check_type": "asci",
            "content": content_result.get("result", {}).get("content", {}),
            "platform": task.get("platform", "instagram")
        }

        compliance_result = await self._delegate_to_agent("compliance", compliance_task)

        return {
            "content": content_result.get("result"),
            "compliance": compliance_result.get("result")
        }

    async def run_analytics(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """
        Run analytics for campaign.

        Args:
            task: Analytics parameters

        Returns:
            Analytics results
        """
        logger.info("Running analytics")

        result = await self._delegate_to_agent("analytics", task)

        return result.get("result", {})

    async def check_compliance(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """
        Check content compliance.

        Args:
            task: Compliance check parameters

        Returns:
            Compliance results
        """
        logger.info("Checking compliance")

        result = await self._delegate_to_agent("compliance", task)

        return result.get("result", {})

    def get_campaign_status(self, campaign_id: str) -> Dict[str, Any]:
        """
        Get current campaign status.

        Args:
            campaign_id: Campaign identifier

        Returns:
            Campaign state
        """
        return self.state_manager.get_state(campaign_id)

    def get_system_status(self) -> Dict[str, Any]:
        """
        Get overall system status.

        Returns:
            System status including all agents
        """
        return {
            "orchestrator": self.get_status(),
            "registered_agents": {
                name: agent.get_status()
                for name, agent in self.registered_agents.items()
            },
            "state_manager": self.state_manager.get_statistics()
        }
