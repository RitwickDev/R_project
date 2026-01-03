# Multi-Agent Orchestration Logic

This document details how agents coordinate, communicate, and execute workflows within the Reach8Media AI architecture.

---

## Task Routing Matrix

| Task Type | Primary Agent | Supporting Agents | Human Checkpoint |
|-----------|---------------|-------------------|------------------|
| Social media caption | Content Agent | Compliance (if influencer) | Before publish |
| Competitor analysis | Research Agent | Analytics (benchmarks) | Report review |
| Campaign report | Analytics Agent | Content (narrative) | Before delivery |
| Influencer content review | Compliance Agent | Research (authenticity) | Before approval |
| Visual asset creation | Design Agent | Compliance (brand check) | Before delivery |
| Ad copy variants | Content Agent | Compliance (claims check) | Before launch |
| Performance optimization | Analytics Agent | Content (creative refresh) | Budget changes |

---

## Workflow Patterns

### Sequential Workflow (Content Calendar)
```
Research Agent (trends) → Content Agent (drafts) → Design Agent (visuals) → Compliance Agent (review) → Human Approval → Publish
```

**Use Case:** Monthly social media calendar creation

**Flow:**
1. Research Agent identifies trending topics and optimal posting times
2. Content Agent drafts captions for all posts
3. Design Agent creates visual assets
4. Compliance Agent validates brand guidelines and regulations
5. Human reviews and approves
6. System schedules for publishing

---

### Parallel Workflow (Campaign Launch)
```
┌→ Content Agent (ad copy)      ─┐
│                                 │
Research Agent → ├→ Design Agent (creatives) ─┼→ Compliance Agent → Human Approval → Launch
│                                 │
└→ Analytics Agent (tracking)   ─┘
```

**Use Case:** Performance marketing campaign setup

**Flow:**
1. Research Agent completes audience analysis
2. Three parallel tracks:
   - Content Agent generates ad copy variants
   - Design Agent creates visual assets
   - Analytics Agent sets up tracking infrastructure
3. Compliance Agent validates all outputs
4. Human reviews and approves
5. Campaign launches

---

### Iterative Workflow (Optimization)
```
Analytics Agent (performance) → Content Agent (refresh) → Compliance Agent (check) → A/B Test → Analytics Agent (results) → [repeat]
```

**Use Case:** Ongoing campaign optimization

**Flow:**
1. Analytics Agent identifies underperforming creatives
2. Content Agent generates new variations
3. Compliance Agent validates changes
4. System launches A/B test
5. Analytics Agent measures results
6. Loop continues until KPI targets met

---

## Handoff Protocols

### Agent-to-Agent Handoff

**Standard Handoff Schema:**
```json
{
  "handoff_id": "unique_id",
  "source_agent": "content_agent",
  "target_agent": "compliance_agent",
  "task_id": "parent_task_id",
  "payload": {
    "content": "Generated content...",
    "context": {
      "client_id": "CLIENT_123",
      "brand_guidelines_url": "https://...",
      "service_line": "social_media"
    },
    "requirements": [
      "Check ASCI compliance",
      "Validate brand voice"
    ]
  },
  "confidence": 0.85,
  "timestamp": "2025-01-03T10:30:00Z",
  "priority": "normal"
}
```

**Handoff Validation:**
- Target agent confirms receipt within 5 seconds
- If no acknowledgment, orchestrator retries 3 times
- After 3 failures, escalate to human operator

---

### Agent-to-Human Escalation

**Escalation Schema:**
```json
{
  "escalation_id": "unique_id",
  "source_agent": "orchestrator",
  "reason": "confidence_below_threshold",
  "task_summary": "Generate social media caption for product launch",
  "agent_outputs": {
    "content_agent": {
      "output": "Draft caption...",
      "confidence": 0.65,
      "issues": ["Brand voice match below threshold"]
    }
  },
  "decision_required": "approve|reject|modify",
  "deadline": "2025-01-03T16:00:00Z",
  "notification_channels": ["slack", "email"],
  "urgency": "medium"
}
```

**Escalation Priority Levels:**
- **CRITICAL:** Compliance violation, client-facing error, SLA breach imminent
- **HIGH:** Budget decision, contract implication, data quality issue
- **MEDIUM:** Low confidence output, creative decision needed
- **LOW:** Optional human review, quality check

---

## State Management

### Workflow State Schema

```json
{
  "workflow_id": "WF_20250103_001",
  "client_id": "CLIENT_123",
  "project_id": "PROJ_456",
  "service_line": "social_media_management",
  "status": "in_progress",
  "current_step": 3,
  "steps": [
    {
      "step_id": 1,
      "agent": "research_agent",
      "status": "completed",
      "started_at": "2025-01-03T09:00:00Z",
      "completed_at": "2025-01-03T09:15:00Z",
      "output": {
        "trends": [...],
        "competitors": [...]
      },
      "confidence": 0.92
    },
    {
      "step_id": 2,
      "agent": "content_agent",
      "status": "completed",
      "started_at": "2025-01-03T09:15:00Z",
      "completed_at": "2025-01-03T09:45:00Z",
      "output": {
        "captions": [...]
      },
      "confidence": 0.88
    },
    {
      "step_id": 3,
      "agent": "design_agent",
      "status": "in_progress",
      "started_at": "2025-01-03T09:45:00Z",
      "completed_at": null,
      "output": null,
      "confidence": null
    }
  ],
  "human_checkpoints": [
    {
      "checkpoint_id": 1,
      "description": "Approve content calendar",
      "required_before_step": 5,
      "status": "pending"
    }
  ],
  "audit_log": [
    {
      "timestamp": "2025-01-03T09:00:00Z",
      "event": "workflow_started",
      "actor": "orchestrator_agent",
      "details": {}
    }
  ],
  "created_at": "2025-01-03T09:00:00Z",
  "updated_at": "2025-01-03T09:50:00Z",
  "deadline": "2025-01-05T17:00:00Z"
}
```

### State Persistence
- **Real-time state:** Redis (TTL: 7 days)
- **Historical state:** PostgreSQL (permanent storage)
- **Sync frequency:** Every state change + every 60 seconds
- **Recovery:** Rebuild from PostgreSQL on Redis failure

---

## Error Handling

### Error Classification

| Error Type | Severity | Retry Strategy | Fallback | Alert Level |
|------------|----------|----------------|----------|-------------|
| Agent timeout | Medium | 3 retries, exponential backoff (2s, 4s, 8s) | Route to alternative agent | Warning |
| API rate limit | Low | Wait and retry with jitter | Queue for later | Info |
| Confidence below threshold | Medium | Escalate to human | Hold for review | Warning |
| Agent failure (exception) | High | 3 retries | Escalate to human | Critical |
| Data quality issue | Medium | Re-fetch from source | Use cached data with flag | Warning |
| Compliance violation | Critical | Block and escalate immediately | No automatic fallback | Critical |
| Authentication failure | High | Refresh credentials and retry | Escalate if persistent | Critical |
| Network timeout | Low | 5 retries, exponential backoff | Queue for later | Info |

### Retry Logic Example (Python)
```python
def execute_with_retry(agent_function, max_retries=3, backoff_factor=2):
    for attempt in range(max_retries):
        try:
            result = agent_function()
            if result.confidence >= CONFIDENCE_THRESHOLD:
                return result
            else:
                log_warning(f"Low confidence: {result.confidence}")
                if attempt == max_retries - 1:
                    escalate_to_human(result)
                    return None
        except RateLimitError:
            wait_time = backoff_factor ** attempt
            time.sleep(wait_time)
        except AgentException as e:
            log_error(f"Agent failure: {e}")
            if attempt == max_retries - 1:
                escalate_to_human(e)
                return None
    return None
```

---

## Performance Monitoring

### Key Metrics

| Metric | Target | Alert Threshold | Measurement |
|--------|--------|-----------------|-------------|
| Agent response time | < 5 seconds | > 10 seconds | P95 latency |
| Workflow completion time | Varies by type | 20% over estimate | Actual vs estimated |
| Confidence score | > 0.8 | < 0.7 | Per agent output |
| Escalation rate | < 15% | > 25% | Escalations / total tasks |
| Error rate | < 2% | > 5% | Errors / total executions |
| Human override rate | < 10% | > 20% | Overrides / approvals |
| Cost per task | Varies by type | 30% over budget | Total LLM costs |

### Monitoring Dashboard Requirements

**Real-time View:**
- Active workflows count
- Agent utilization (% busy)
- Queue depth per agent
- Current error rate
- Pending human approvals

**Historical View:**
- Task volume trends
- Cost analysis by service line
- Agent performance comparison
- Escalation pattern analysis
- SLA compliance rate

---

## Load Balancing & Scaling

### Agent Capacity Management

```python
AGENT_CAPACITY = {
    "orchestrator": 100,  # Can handle 100 concurrent workflows
    "content_agent": 50,
    "research_agent": 30,
    "analytics_agent": 40,
    "compliance_agent": 60,
    "design_agent": 20
}

def route_with_load_balancing(task, primary_agent):
    current_load = get_agent_load(primary_agent)

    if current_load >= AGENT_CAPACITY[primary_agent] * 0.9:
        # Agent at 90% capacity
        if has_alternative_agent(primary_agent):
            alternative = get_alternative_agent(primary_agent)
            log_info(f"Routing to alternative: {alternative}")
            return alternative
        else:
            # Queue task for later
            queue_task(task, primary_agent)
            return None

    return primary_agent
```

### Auto-scaling Triggers
- **Scale up:** Agent utilization > 80% for 5 minutes
- **Scale down:** Agent utilization < 20% for 15 minutes
- **Max instances per agent:** 10
- **Min instances per agent:** 1

---

## Compliance & Audit

### Audit Log Requirements

Every agent action must log:
- **Timestamp:** ISO 8601 format with timezone
- **Agent ID:** Unique identifier
- **Task ID:** Parent workflow identifier
- **Action:** Description of action taken
- **Input:** Sanitized input data (PII redacted)
- **Output:** Agent output (PII redacted)
- **Confidence:** Confidence score
- **Decision:** Automated decision or human escalation
- **User:** Human operator if escalated

### Retention Policy
- **Active workflows:** 30 days in Redis + PostgreSQL
- **Completed workflows:** 2 years in PostgreSQL
- **Audit logs:** 7 years (compliance requirement)
- **PII data:** Deleted per DPDP Act data retention rules

---

## Testing & Validation

### Agent Testing Protocol

**Unit Tests (per agent):**
- Input validation
- Output format compliance
- Confidence score accuracy
- Error handling
- Escalation logic

**Integration Tests:**
- Agent-to-agent handoffs
- Workflow execution (sequential, parallel, iterative)
- State persistence and recovery
- Human-in-the-loop flows

**Load Tests:**
- Concurrent workflow handling
- Agent capacity limits
- Rate limit behavior
- Auto-scaling triggers

**Compliance Tests:**
- ASCI validation accuracy
- DPDP consent verification
- Brand guideline enforcement
- Audit log completeness

---

[← Back: Agent Specifications](agent_specifications.md) | [Next: Technology Stack →](technology_stack.md)
