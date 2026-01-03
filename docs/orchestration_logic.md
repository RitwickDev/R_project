# Orchestration Logic Documentation

## Overview
This document describes the orchestration patterns, workflow management, state management, and error handling strategies for the multi-agent AI system.

---

## Table of Contents
1. [Workflow Patterns](#workflow-patterns)
2. [State Management](#state-management)
3. [Task Coordination](#task-coordination)
4. [Error Handling](#error-handling)
5. [Message Queue System](#message-queue-system)
6. [Event-Driven Architecture](#event-driven-architecture)
7. [Performance Optimization](#performance-optimization)

---

## Workflow Patterns

### 1. Sequential Workflow
Tasks execute one after another in a defined order.

```
Request → Agent A → Agent B → Agent C → Response
```

**Use Case**: Campaign creation pipeline
```
User Request
    ↓
Content Agent (Generate content)
    ↓
Compliance Agent (Check compliance)
    ↓
Design Agent (Create visuals)
    ↓
Final Output
```

**Implementation**:
```python
async def sequential_workflow(task):
    # Step 1: Generate content
    content = await content_agent.generate(task)

    # Step 2: Check compliance
    compliance = await compliance_agent.check(content)
    if not compliance.approved:
        return handle_compliance_failure(compliance)

    # Step 3: Create design
    design = await design_agent.create(content)

    return aggregate_results(content, compliance, design)
```

---

### 2. Parallel Workflow
Independent tasks execute simultaneously for faster processing.

```
                    ┌─→ Agent A ─┐
Request → Orchestrator ├─→ Agent B ─┤→ Aggregator → Response
                    └─→ Agent C ─┘
```

**Use Case**: Market research and competitor analysis
```
User Request
    ↓
Orchestrator
    ├─→ Research Agent (Market trends)
    ├─→ Research Agent (Competitor analysis)
    └─→ Research Agent (Influencer discovery)
    ↓
Aggregate Results
    ↓
Final Report
```

**Implementation**:
```python
async def parallel_workflow(task):
    # Execute all tasks concurrently
    results = await asyncio.gather(
        research_agent.analyze_market(task),
        research_agent.analyze_competitors(task),
        research_agent.discover_influencers(task),
        return_exceptions=True
    )

    # Handle any failures
    successful_results = [r for r in results if not isinstance(r, Exception)]

    return aggregate_results(successful_results)
```

---

### 3. Conditional Workflow
Execution path depends on intermediate results or conditions.

```
Request → Agent A → Decision Point → [Pass] → Agent B → Response
                           ↓
                        [Fail] → Error Handler → Retry/Exit
```

**Use Case**: Content generation with compliance checking
```
User Request
    ↓
Content Agent (Generate)
    ↓
Compliance Agent (Check)
    ├─→ [Approved] → Design Agent → Done
    └─→ [Rejected] → Content Agent (Regenerate) → Loop
```

**Implementation**:
```python
async def conditional_workflow(task, max_retries=3):
    for attempt in range(max_retries):
        # Generate content
        content = await content_agent.generate(task)

        # Check compliance
        compliance = await compliance_agent.check(content)

        if compliance.approved:
            # Proceed to design
            design = await design_agent.create(content)
            return {"content": content, "design": design}

        # Modify task based on compliance feedback
        task = incorporate_feedback(task, compliance.violations)

    raise ComplianceError("Failed to generate compliant content after retries")
```

---

### 4. Fan-Out/Fan-In Pattern
Distribute work to multiple agents, then aggregate results.

```
                ┌─→ Agent A1 ─┐
Request → Split ├─→ Agent A2 ─┤→ Fan-In → Response
                └─→ Agent A3 ─┘
```

**Use Case**: Content A/B testing variant generation
```
User Request
    ↓
Content Agent
    ├─→ Generate Variant 1
    ├─→ Generate Variant 2
    ├─→ Generate Variant 3
    └─→ Generate Variant 4
    ↓
Analytics Agent (Predict best performer)
    ↓
Return Top 2 Variants
```

**Implementation**:
```python
async def fan_out_fan_in_workflow(task, num_variants=4):
    # Fan-out: Generate multiple variants
    variant_tasks = [
        content_agent.generate_variant(task, seed=i)
        for i in range(num_variants)
    ]
    variants = await asyncio.gather(*variant_tasks)

    # Fan-in: Analyze and rank variants
    analysis = await analytics_agent.predict_performance(variants)

    # Return top performers
    return sorted(analysis, key=lambda x: x.predicted_score, reverse=True)[:2]
```

---

### 5. Pipeline Pattern
Data flows through a series of transformation stages.

```
Input → Stage 1 → Stage 2 → Stage 3 → Stage 4 → Output
```

**Use Case**: Campaign creation pipeline
```
Campaign Brief
    ↓
Research Agent (Market insights)
    ↓
Content Agent (Generate posts)
    ↓
Compliance Agent (Verify compliance)
    ↓
Design Agent (Create visuals)
    ↓
Analytics Agent (Predict performance)
    ↓
Final Campaign Package
```

**Implementation**:
```python
async def pipeline_workflow(campaign_brief):
    pipeline_stages = [
        ("research", research_agent.analyze),
        ("content", content_agent.generate),
        ("compliance", compliance_agent.check),
        ("design", design_agent.create),
        ("analytics", analytics_agent.predict)
    ]

    data = campaign_brief
    results = {}

    for stage_name, stage_func in pipeline_stages:
        data = await stage_func(data)
        results[stage_name] = data

        # Log progress
        log_pipeline_stage(stage_name, data)

    return results
```

---

### 6. Saga Pattern
Distributed transaction with compensating actions for rollback.

```
Step 1 → Step 2 → Step 3 → [Failure] → Undo 3 → Undo 2 → Undo 1
```

**Use Case**: Campaign launch with budget allocation
```
Create Campaign
    ↓
Allocate Budget
    ↓
Schedule Posts
    ↓
[Payment Fails]
    ↓
Cancel Schedule
    ↓
Release Budget
    ↓
Delete Campaign
```

**Implementation**:
```python
class Saga:
    def __init__(self):
        self.executed_steps = []

    async def execute(self, steps):
        try:
            for step in steps:
                result = await step.execute()
                self.executed_steps.append((step, result))
        except Exception as e:
            # Rollback in reverse order
            await self.rollback()
            raise e

    async def rollback(self):
        for step, result in reversed(self.executed_steps):
            await step.compensate(result)

# Usage
async def campaign_launch_saga(campaign):
    saga = Saga()
    steps = [
        CreateCampaignStep(campaign),
        AllocateBudgetStep(campaign),
        SchedulePostsStep(campaign),
        ProcessPaymentStep(campaign)
    ]
    await saga.execute(steps)
```

---

## State Management

### State Schema

```json
{
  "campaign_id": "string (uuid)",
  "status": "string (draft|pending|active|completed|failed)",
  "created_at": "timestamp",
  "updated_at": "timestamp",
  "context": {
    "brand": "object",
    "objectives": "object",
    "target_audience": "object"
  },
  "workflow": {
    "current_stage": "string",
    "completed_stages": "array[string]",
    "pending_stages": "array[string]"
  },
  "results": {
    "research": "object",
    "content": "object",
    "compliance": "object",
    "design": "object",
    "analytics": "object"
  },
  "metadata": {
    "priority": "string",
    "retries": "number",
    "errors": "array[object]"
  }
}
```

### State Store Implementation

```python
from typing import Dict, Any
import json
import redis
from datetime import datetime, timedelta

class StateStore:
    def __init__(self, redis_client: redis.Redis):
        self.redis = redis_client
        self.ttl = timedelta(days=30)

    def get_state(self, campaign_id: str) -> Dict[str, Any]:
        """Retrieve campaign state."""
        state_json = self.redis.get(f"campaign:{campaign_id}")
        if not state_json:
            raise ValueError(f"Campaign {campaign_id} not found")
        return json.loads(state_json)

    def set_state(self, campaign_id: str, state: Dict[str, Any]):
        """Save campaign state."""
        state["updated_at"] = datetime.utcnow().isoformat()
        self.redis.setex(
            f"campaign:{campaign_id}",
            self.ttl,
            json.dumps(state)
        )

    def update_state(self, campaign_id: str, updates: Dict[str, Any]):
        """Partial state update."""
        state = self.get_state(campaign_id)
        state.update(updates)
        self.set_state(campaign_id, state)

    def delete_state(self, campaign_id: str):
        """Remove campaign state."""
        self.redis.delete(f"campaign:{campaign_id}")

    def get_all_campaigns(self, status: str = None) -> list:
        """Get all campaigns, optionally filtered by status."""
        keys = self.redis.keys("campaign:*")
        campaigns = []
        for key in keys:
            state = json.loads(self.redis.get(key))
            if status is None or state.get("status") == status:
                campaigns.append(state)
        return campaigns
```

### State Transitions

```python
from enum import Enum

class CampaignStatus(Enum):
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

def transition_state(current_status: CampaignStatus, new_status: CampaignStatus) -> bool:
    """Validate state transition."""
    if new_status in STATE_TRANSITIONS.get(current_status, []):
        return True
    raise ValueError(f"Invalid transition from {current_status} to {new_status}")
```

---

## Task Coordination

### Task Queue System

```python
from queue import PriorityQueue
from dataclasses import dataclass, field
from typing import Any
import asyncio

@dataclass(order=True)
class Task:
    priority: int
    task_id: str = field(compare=False)
    agent_type: str = field(compare=False)
    payload: Any = field(compare=False)
    retry_count: int = field(default=0, compare=False)
    max_retries: int = field(default=3, compare=False)

class TaskCoordinator:
    def __init__(self):
        self.task_queue = PriorityQueue()
        self.results = {}
        self.running_tasks = {}

    def add_task(self, task: Task):
        """Add task to queue with priority."""
        self.task_queue.put((task.priority, task))

    async def process_queue(self):
        """Process tasks from queue."""
        while not self.task_queue.empty():
            priority, task = self.task_queue.get()

            # Skip if already completed
            if task.task_id in self.results:
                continue

            try:
                # Execute task
                agent = self.get_agent(task.agent_type)
                result = await agent.execute(task.payload)
                self.results[task.task_id] = result

            except Exception as e:
                # Retry logic
                if task.retry_count < task.max_retries:
                    task.retry_count += 1
                    self.task_queue.put((priority, task))
                else:
                    self.results[task.task_id] = {"error": str(e)}

    def get_agent(self, agent_type: str):
        """Get agent instance by type."""
        # Implementation to retrieve agent
        pass
```

### Dependency Management

```python
from typing import List, Set

class TaskDependencyGraph:
    def __init__(self):
        self.graph = {}  # task_id -> list of dependent task_ids
        self.completed = set()

    def add_dependency(self, task_id: str, depends_on: List[str]):
        """Define task dependencies."""
        self.graph[task_id] = depends_on

    def can_execute(self, task_id: str) -> bool:
        """Check if all dependencies are completed."""
        dependencies = self.graph.get(task_id, [])
        return all(dep in self.completed for dep in dependencies)

    def mark_completed(self, task_id: str):
        """Mark task as completed."""
        self.completed.add(task_id)

    def get_ready_tasks(self) -> List[str]:
        """Get all tasks ready for execution."""
        return [
            task_id for task_id in self.graph.keys()
            if task_id not in self.completed and self.can_execute(task_id)
        ]

# Example usage
async def execute_with_dependencies(tasks):
    dep_graph = TaskDependencyGraph()

    # Define dependencies
    dep_graph.add_dependency("design", ["content", "compliance"])
    dep_graph.add_dependency("analytics", ["design"])

    while dep_graph.get_ready_tasks():
        ready_tasks = dep_graph.get_ready_tasks()

        # Execute ready tasks in parallel
        results = await asyncio.gather(
            *[execute_task(task_id) for task_id in ready_tasks]
        )

        # Mark as completed
        for task_id in ready_tasks:
            dep_graph.mark_completed(task_id)
```

---

## Error Handling

### Error Types and Handlers

```python
class AgentError(Exception):
    """Base exception for agent errors."""
    def __init__(self, message: str, agent: str, recoverable: bool = True):
        self.message = message
        self.agent = agent
        self.recoverable = recoverable
        super().__init__(self.message)

class ValidationError(AgentError):
    """Input validation failed."""
    pass

class ComplianceError(AgentError):
    """Compliance check failed."""
    def __init__(self, message: str, violations: list):
        super().__init__(message, "compliance", recoverable=True)
        self.violations = violations

class TimeoutError(AgentError):
    """Operation exceeded time limit."""
    pass

class ResourceError(AgentError):
    """Insufficient resources."""
    pass

class ExternalAPIError(AgentError):
    """Third-party API failure."""
    pass
```

### Retry Strategy

```python
import asyncio
from functools import wraps

def retry_with_backoff(max_retries=5, base_delay=1, max_delay=32):
    """Decorator for exponential backoff retry."""
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            for attempt in range(max_retries):
                try:
                    return await func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_retries - 1:
                        raise

                    delay = min(base_delay * (2 ** attempt), max_delay)
                    print(f"Attempt {attempt + 1} failed: {e}. Retrying in {delay}s...")
                    await asyncio.sleep(delay)

        return wrapper
    return decorator

# Usage
@retry_with_backoff(max_retries=5)
async def call_external_api(url):
    # API call implementation
    pass
```

### Circuit Breaker Pattern

```python
from datetime import datetime, timedelta
from enum import Enum

class CircuitState(Enum):
    CLOSED = "closed"  # Normal operation
    OPEN = "open"      # Failing, reject requests
    HALF_OPEN = "half_open"  # Testing if recovered

class CircuitBreaker:
    def __init__(self, failure_threshold=5, recovery_timeout=60):
        self.failure_threshold = failure_threshold
        self.recovery_timeout = recovery_timeout
        self.failure_count = 0
        self.last_failure_time = None
        self.state = CircuitState.CLOSED

    async def call(self, func, *args, **kwargs):
        """Execute function with circuit breaker protection."""
        if self.state == CircuitState.OPEN:
            if self._should_attempt_reset():
                self.state = CircuitState.HALF_OPEN
            else:
                raise Exception("Circuit breaker is OPEN")

        try:
            result = await func(*args, **kwargs)
            self._on_success()
            return result
        except Exception as e:
            self._on_failure()
            raise e

    def _on_success(self):
        """Reset on successful call."""
        self.failure_count = 0
        self.state = CircuitState.CLOSED

    def _on_failure(self):
        """Increment failure count and open circuit if threshold reached."""
        self.failure_count += 1
        self.last_failure_time = datetime.utcnow()

        if self.failure_count >= self.failure_threshold:
            self.state = CircuitState.OPEN

    def _should_attempt_reset(self):
        """Check if enough time has passed to attempt recovery."""
        if self.last_failure_time is None:
            return False
        return datetime.utcnow() - self.last_failure_time > timedelta(seconds=self.recovery_timeout)

# Usage
circuit_breaker = CircuitBreaker()

async def call_unreliable_service():
    return await circuit_breaker.call(external_api_call)
```

### Error Recovery Strategies

```python
class ErrorRecoveryHandler:
    def __init__(self, orchestrator):
        self.orchestrator = orchestrator

    async def handle_error(self, error: AgentError, context: dict):
        """Main error handling dispatcher."""
        if isinstance(error, ValidationError):
            return await self._handle_validation_error(error, context)
        elif isinstance(error, ComplianceError):
            return await self._handle_compliance_error(error, context)
        elif isinstance(error, TimeoutError):
            return await self._handle_timeout_error(error, context)
        elif isinstance(error, ResourceError):
            return await self._handle_resource_error(error, context)
        elif isinstance(error, ExternalAPIError):
            return await self._handle_api_error(error, context)
        else:
            return await self._handle_unknown_error(error, context)

    async def _handle_validation_error(self, error: ValidationError, context: dict):
        """Handle input validation errors."""
        # Request corrected input from user
        return {
            "status": "failed",
            "error": error.message,
            "recovery": "manual_intervention_required"
        }

    async def _handle_compliance_error(self, error: ComplianceError, context: dict):
        """Handle compliance violations."""
        # Attempt to regenerate compliant content
        modified_task = incorporate_compliance_feedback(
            context["task"],
            error.violations
        )
        return await self.orchestrator.retry_task(modified_task)

    async def _handle_timeout_error(self, error: TimeoutError, context: dict):
        """Handle timeout errors."""
        # Retry with extended timeout or break into smaller tasks
        return await self.orchestrator.retry_with_longer_timeout(context["task"])

    async def _handle_resource_error(self, error: ResourceError, context: dict):
        """Handle resource exhaustion."""
        # Queue task for later or scale resources
        return await self.orchestrator.queue_for_later(context["task"])

    async def _handle_api_error(self, error: ExternalAPIError, context: dict):
        """Handle external API failures."""
        # Use fallback service or retry with backoff
        if self._has_fallback(error.agent):
            return await self.orchestrator.use_fallback(context["task"])
        else:
            return await self.orchestrator.retry_with_backoff(context["task"])

    async def _handle_unknown_error(self, error: Exception, context: dict):
        """Handle unexpected errors."""
        # Log for investigation and fail gracefully
        log_critical_error(error, context)
        return {
            "status": "failed",
            "error": "An unexpected error occurred",
            "recovery": "manual_investigation_required"
        }
```

---

## Message Queue System

### Message Format

```python
from dataclasses import dataclass
from datetime import datetime
from typing import Any, Optional
import uuid

@dataclass
class Message:
    message_id: str
    from_agent: str
    to_agent: str
    timestamp: datetime
    priority: int
    message_type: str  # request|response|notification|error
    payload: Any
    campaign_id: Optional[str] = None
    task_id: Optional[str] = None
    parent_message_id: Optional[str] = None

    @classmethod
    def create(cls, from_agent: str, to_agent: str, message_type: str, payload: Any, **kwargs):
        """Factory method to create new message."""
        return cls(
            message_id=str(uuid.uuid4()),
            from_agent=from_agent,
            to_agent=to_agent,
            timestamp=datetime.utcnow(),
            priority=kwargs.get("priority", 5),
            message_type=message_type,
            payload=payload,
            campaign_id=kwargs.get("campaign_id"),
            task_id=kwargs.get("task_id"),
            parent_message_id=kwargs.get("parent_message_id")
        )
```

### Message Queue Implementation

```python
import asyncio
from collections import defaultdict

class MessageQueue:
    def __init__(self):
        self.queues = defaultdict(asyncio.Queue)
        self.subscribers = defaultdict(list)

    async def publish(self, message: Message):
        """Publish message to agent's queue."""
        await self.queues[message.to_agent].put(message)

        # Also notify subscribers
        for callback in self.subscribers[message.to_agent]:
            await callback(message)

    async def subscribe(self, agent_name: str, callback):
        """Subscribe to messages for an agent."""
        self.subscribers[agent_name].append(callback)

    async def get_message(self, agent_name: str, timeout: float = None):
        """Get next message for agent."""
        try:
            return await asyncio.wait_for(
                self.queues[agent_name].get(),
                timeout=timeout
            )
        except asyncio.TimeoutError:
            return None

    def queue_size(self, agent_name: str) -> int:
        """Get number of pending messages for agent."""
        return self.queues[agent_name].qsize()
```

---

## Event-Driven Architecture

### Event Types

```python
from enum import Enum

class EventType(Enum):
    # Campaign events
    CAMPAIGN_CREATED = "campaign.created"
    CAMPAIGN_UPDATED = "campaign.updated"
    CAMPAIGN_COMPLETED = "campaign.completed"
    CAMPAIGN_FAILED = "campaign.failed"

    # Content events
    CONTENT_GENERATED = "content.generated"
    CONTENT_APPROVED = "content.approved"
    CONTENT_REJECTED = "content.rejected"

    # Compliance events
    COMPLIANCE_CHECKED = "compliance.checked"
    COMPLIANCE_VIOLATION = "compliance.violation"

    # Analytics events
    ANALYTICS_UPDATED = "analytics.updated"
    THRESHOLD_EXCEEDED = "analytics.threshold_exceeded"

    # Design events
    DESIGN_CREATED = "design.created"
    DESIGN_APPROVED = "design.approved"

    # Research events
    RESEARCH_COMPLETED = "research.completed"
    INFLUENCER_DISCOVERED = "research.influencer_discovered"
```

### Event Bus Implementation

```python
from typing import Callable, List
import asyncio

class EventBus:
    def __init__(self):
        self.subscribers = defaultdict(list)

    def subscribe(self, event_type: EventType, handler: Callable):
        """Subscribe to event type."""
        self.subscribers[event_type].append(handler)

    def unsubscribe(self, event_type: EventType, handler: Callable):
        """Unsubscribe from event type."""
        if handler in self.subscribers[event_type]:
            self.subscribers[event_type].remove(handler)

    async def publish(self, event_type: EventType, event_data: dict):
        """Publish event to all subscribers."""
        handlers = self.subscribers[event_type]

        if not handlers:
            return

        # Execute all handlers concurrently
        await asyncio.gather(
            *[handler(event_data) for handler in handlers],
            return_exceptions=True
        )

    def get_subscriber_count(self, event_type: EventType) -> int:
        """Get number of subscribers for event."""
        return len(self.subscribers[event_type])

# Example usage
event_bus = EventBus()

# Subscribe to events
async def handle_content_generated(event_data):
    print(f"Content generated: {event_data}")
    # Trigger compliance check
    await compliance_agent.check(event_data["content"])

event_bus.subscribe(EventType.CONTENT_GENERATED, handle_content_generated)

# Publish event
await event_bus.publish(EventType.CONTENT_GENERATED, {
    "campaign_id": "123",
    "content": "Sample content"
})
```

---

## Performance Optimization

### Caching Strategy

```python
from functools import wraps
import hashlib
import json

class CacheManager:
    def __init__(self, redis_client):
        self.redis = redis_client
        self.ttl = 3600  # 1 hour default

    def cache_key(self, func_name: str, args, kwargs) -> str:
        """Generate cache key from function and arguments."""
        key_data = {
            "function": func_name,
            "args": args,
            "kwargs": kwargs
        }
        key_string = json.dumps(key_data, sort_keys=True)
        return hashlib.md5(key_string.encode()).hexdigest()

    async def get(self, key: str):
        """Get cached value."""
        value = self.redis.get(key)
        if value:
            return json.loads(value)
        return None

    async def set(self, key: str, value: Any, ttl: int = None):
        """Set cached value."""
        ttl = ttl or self.ttl
        self.redis.setex(key, ttl, json.dumps(value))

    def cached(self, ttl: int = None):
        """Decorator for caching function results."""
        def decorator(func):
            @wraps(func)
            async def wrapper(*args, **kwargs):
                cache_key = self.cache_key(func.__name__, args, kwargs)

                # Try to get from cache
                cached_value = await self.get(cache_key)
                if cached_value is not None:
                    return cached_value

                # Execute function
                result = await func(*args, **kwargs)

                # Cache result
                await self.set(cache_key, result, ttl)

                return result
            return wrapper
        return decorator

# Usage
cache_manager = CacheManager(redis_client)

@cache_manager.cached(ttl=1800)
async def expensive_research(query: str):
    # Expensive operation
    return await research_agent.analyze(query)
```

### Rate Limiting

```python
from datetime import datetime, timedelta

class RateLimiter:
    def __init__(self, redis_client):
        self.redis = redis_client

    async def is_allowed(self, key: str, max_requests: int, window_seconds: int) -> bool:
        """Check if request is allowed under rate limit."""
        now = datetime.utcnow()
        window_start = now - timedelta(seconds=window_seconds)

        # Remove old entries
        self.redis.zremrangebyscore(f"rate:{key}", 0, window_start.timestamp())

        # Count requests in window
        request_count = self.redis.zcard(f"rate:{key}")

        if request_count < max_requests:
            # Add new request
            self.redis.zadd(f"rate:{key}", {now.timestamp(): now.timestamp()})
            self.redis.expire(f"rate:{key}", window_seconds)
            return True

        return False

    def rate_limit(self, max_requests: int, window_seconds: int):
        """Decorator for rate limiting."""
        def decorator(func):
            @wraps(func)
            async def wrapper(*args, **kwargs):
                key = f"{func.__name__}:{args[0] if args else 'default'}"

                if await self.is_allowed(key, max_requests, window_seconds):
                    return await func(*args, **kwargs)
                else:
                    raise Exception(f"Rate limit exceeded: {max_requests} requests per {window_seconds}s")

            return wrapper
        return decorator

# Usage
rate_limiter = RateLimiter(redis_client)

@rate_limiter.rate_limit(max_requests=100, window_seconds=60)
async def generate_content(prompt: str):
    return await content_agent.generate(prompt)
```

### Load Balancing

```python
from typing import List
import random

class LoadBalancer:
    def __init__(self, agents: List[Any]):
        self.agents = agents
        self.current_index = 0

    def round_robin(self):
        """Round-robin load balancing."""
        agent = self.agents[self.current_index]
        self.current_index = (self.current_index + 1) % len(self.agents)
        return agent

    def random_selection(self):
        """Random load balancing."""
        return random.choice(self.agents)

    def least_loaded(self):
        """Select agent with least load."""
        return min(self.agents, key=lambda a: a.current_load)

    async def execute(self, task: Any, strategy: str = "round_robin"):
        """Execute task using load balancing strategy."""
        if strategy == "round_robin":
            agent = self.round_robin()
        elif strategy == "random":
            agent = self.random_selection()
        elif strategy == "least_loaded":
            agent = self.least_loaded()
        else:
            raise ValueError(f"Unknown strategy: {strategy}")

        return await agent.execute(task)
```

---

## Monitoring and Observability

### Metrics Collection

```python
from dataclasses import dataclass
from datetime import datetime
from typing import Dict

@dataclass
class Metric:
    name: str
    value: float
    timestamp: datetime
    tags: Dict[str, str]

class MetricsCollector:
    def __init__(self):
        self.metrics = []

    def record(self, name: str, value: float, **tags):
        """Record a metric."""
        metric = Metric(
            name=name,
            value=value,
            timestamp=datetime.utcnow(),
            tags=tags
        )
        self.metrics.append(metric)

    def increment(self, name: str, **tags):
        """Increment a counter."""
        self.record(name, 1, **tags)

    def timing(self, name: str, duration: float, **tags):
        """Record a timing metric."""
        self.record(name, duration, metric_type="timing", **tags)

# Usage
metrics = MetricsCollector()

async def monitored_operation():
    start = datetime.utcnow()

    try:
        result = await perform_operation()
        metrics.increment("operation.success", agent="content")
        return result
    except Exception as e:
        metrics.increment("operation.failure", agent="content", error=type(e).__name__)
        raise
    finally:
        duration = (datetime.utcnow() - start).total_seconds()
        metrics.timing("operation.duration", duration, agent="content")
```

---

## Conclusion

This orchestration logic provides a robust foundation for coordinating multiple AI agents in a production environment. Key features include:

- **Flexible Workflow Patterns**: Support for sequential, parallel, conditional, and complex workflows
- **Robust State Management**: Persistent state with Redis, proper state transitions
- **Comprehensive Error Handling**: Retry strategies, circuit breakers, recovery handlers
- **Event-Driven Architecture**: Loosely coupled agents communicating via events
- **Performance Optimization**: Caching, rate limiting, load balancing
- **Observability**: Metrics collection and monitoring

The system is designed to be scalable, maintainable, and resilient to failures while providing excellent performance for real-time influencer marketing campaigns.
