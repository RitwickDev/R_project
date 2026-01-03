# Technology Stack Documentation

## Overview
Complete technology stack for the multi-agent AI system with Indian market pricing, infrastructure requirements, and implementation recommendations.

---

## Table of Contents
1. [Core Technologies](#core-technologies)
2. [AI/ML Models](#aiml-models)
3. [Infrastructure & Hosting](#infrastructure--hosting)
4. [Databases & Storage](#databases--storage)
5. [APIs & Integrations](#apis--integrations)
6. [Development Tools](#development-tools)
7. [Cost Analysis (Indian Market)](#cost-analysis-indian-market)
8. [Deployment Architecture](#deployment-architecture)

---

## Core Technologies

### Programming Language: Python 3.11+

**Why Python?**
- Rich ecosystem for AI/ML (transformers, langchain, OpenAI SDK)
- Excellent async support (asyncio) for concurrent operations
- Strong community and libraries for data processing
- Easy integration with all major AI APIs

**Key Libraries:**
```python
# requirements.txt
python==3.11.5
fastapi==0.104.1          # API framework
uvicorn==0.24.0           # ASGI server
pydantic==2.4.2           # Data validation
asyncio==3.4.3            # Async operations
redis==5.0.1              # Caching and state management
celery==5.3.4             # Task queue
sqlalchemy==2.0.23        # ORM
alembic==1.12.1           # Database migrations
httpx==0.25.1             # Async HTTP client
pytest==7.4.3             # Testing
pytest-asyncio==0.21.1    # Async testing
```

### Web Framework: FastAPI

**Features:**
- High performance (async/await support)
- Automatic API documentation (Swagger/OpenAPI)
- Built-in data validation
- WebSocket support for real-time features

**Example API Structure:**
```python
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="AI Agent System API")

class CampaignRequest(BaseModel):
    brand_name: str
    objectives: list[str]
    budget: float
    target_audience: dict

@app.post("/api/campaigns")
async def create_campaign(request: CampaignRequest):
    orchestrator = OrchestratorAgent()
    result = await orchestrator.create_campaign(request)
    return result

@app.get("/api/campaigns/{campaign_id}")
async def get_campaign(campaign_id: str):
    state = state_store.get_state(campaign_id)
    return state
```

---

## AI/ML Models

### 1. Large Language Models (LLMs)

#### Option A: OpenAI GPT-4
**Use Cases:** Content generation, complex reasoning, compliance checking

**Pricing (Indian Market - 2026):**
- GPT-4 Turbo: ₹0.008/1K input tokens, ₹0.024/1K output tokens
- GPT-4: ₹0.24/1K input tokens, ₹0.72/1K output tokens
- GPT-3.5 Turbo: ₹0.004/1K input tokens, ₹0.012/1K output tokens

**Monthly Estimate (1000 campaigns):**
- Content generation: ~50M tokens → ₹6,00,000
- Compliance checking: ~10M tokens → ₹1,20,000
- **Total: ₹7,20,000/month**

```python
import openai

openai.api_key = "your-api-key"

async def generate_content(prompt: str) -> str:
    response = await openai.ChatCompletion.acreate(
        model="gpt-4-turbo",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7,
        max_tokens=500
    )
    return response.choices[0].message.content
```

#### Option B: Anthropic Claude 3
**Use Cases:** Long-context analysis, nuanced content generation

**Pricing:**
- Claude 3 Opus: ₹0.12/1K input tokens, ₹0.60/1K output tokens
- Claude 3 Sonnet: ₹0.024/1K input tokens, ₹0.12/1K output tokens
- Claude 3 Haiku: ₹0.002/1K input tokens, ₹0.010/1K output tokens

**Monthly Estimate (1000 campaigns):**
- **Total: ₹8,50,000/month** (using mix of Sonnet and Haiku)

#### Option C: Open-Source Models (Self-Hosted)
**Models:**
- Llama 3 70B (Meta)
- Mistral 8x7B (Mixtral)
- Gemma 7B (Google)

**Advantages:**
- No per-token costs
- Data privacy
- Customization possible

**Infrastructure Costs:**
- 4x NVIDIA A100 GPUs (AWS p4d.24xlarge): ₹8,50,000/month
- OR 8x NVIDIA T4 GPUs (AWS g4dn.12xlarge): ₹3,20,000/month
- **More cost-effective for >10,000 campaigns/month**

```python
from transformers import AutoModelForCausalLM, AutoTokenizer
import torch

model = AutoModelForCausalLM.from_pretrained(
    "meta-llama/Llama-3-70B",
    device_map="auto",
    torch_dtype=torch.float16
)
tokenizer = AutoTokenizer.from_pretrained("meta-llama/Llama-3-70B")

def generate_content(prompt: str) -> str:
    inputs = tokenizer(prompt, return_tensors="pt").to("cuda")
    outputs = model.generate(**inputs, max_length=500)
    return tokenizer.decode(outputs[0])
```

### 2. Image Generation

#### DALL-E 3 (OpenAI)
**Pricing:**
- Standard (1024×1024): ₹0.32 per image
- HD (1024×1792): ₹0.96 per image

**Monthly Estimate (1000 campaigns, 5 images each):**
- 5,000 images × ₹0.32 = **₹1,60,000/month**

#### Stable Diffusion (Self-Hosted)
**Infrastructure:**
- Single NVIDIA A10G GPU: ₹45,000/month
- Can generate 1000+ images/hour
- **More cost-effective for high volume**

### 3. Embeddings for Search/RAG

#### OpenAI Embeddings
**Pricing:** ₹0.0001/1K tokens

**Use Cases:**
- Similar campaign search
- Knowledge base retrieval
- Influencer matching

**Monthly Estimate:**
- 100M tokens → **₹10,000/month**

---

## Infrastructure & Hosting

### Option 1: AWS (Amazon Web Services) - India Region (ap-south-1)

#### Compute (ECS Fargate)
- **Orchestrator Service:** 4 vCPU, 8GB RAM → ₹25,000/month
- **Agent Services (6 agents):** 2 vCPU, 4GB RAM each → ₹60,000/month
- **API Gateway:** ₹15,000/month
- **Total Compute: ₹1,00,000/month**

#### Networking
- **Load Balancer (ALB):** ₹20,000/month
- **Data Transfer:** ~1TB → ₹10,000/month
- **Total Networking: ₹30,000/month**

#### Storage
- **S3 (1TB):** ₹2,000/month
- **EBS (500GB SSD):** ₹5,000/month
- **Total Storage: ₹7,000/month**

**AWS Total: ₹1,37,000/month**

### Option 2: Google Cloud Platform - India Region (asia-south1)

#### Compute (Cloud Run)
- **Auto-scaling containers:** ₹80,000/month (average load)
- **Cloud Functions:** ₹15,000/month
- **Total Compute: ₹95,000/month**

#### Networking
- **Load Balancer:** ₹18,000/month
- **Egress Traffic:** ₹12,000/month
- **Total Networking: ₹30,000/month**

**GCP Total: ₹1,25,000/month**

### Option 3: Azure - India Region (Central India)

#### Compute
- **Container Instances:** ₹85,000/month
- **Functions:** ₹12,000/month
- **Total Compute: ₹97,000/month**

#### Networking
- **Application Gateway:** ₹20,000/month

**Azure Total: ₹1,17,000/month**

### Option 4: DigitalOcean - Bangalore Datacenter (Cost-Effective)

#### Droplets
- **Load Balancer Droplet:** 4GB RAM → ₹3,200/month
- **Orchestrator:** 8GB RAM → ₹6,400/month
- **6 Agent Droplets:** 4GB RAM each → ₹19,200/month
- **Database Droplet:** 8GB RAM → ₹6,400/month
- **Redis Droplet:** 4GB RAM → ₹3,200/month

**DigitalOcean Total: ₹38,400/month** (Most cost-effective!)

---

## Databases & Storage

### Primary Database: PostgreSQL

#### Managed Services Pricing (India)

**AWS RDS PostgreSQL:**
- db.t3.medium (2 vCPU, 4GB): ₹12,000/month
- db.m5.large (2 vCPU, 8GB): ₹25,000/month
- **Recommended:** db.t3.large (2 vCPU, 8GB) → **₹18,000/month**

**DigitalOcean Managed Database:**
- 2 vCPU, 4GB RAM, 40GB storage → **₹8,800/month**

**Self-Hosted (Most Cost-Effective):**
- DigitalOcean Droplet 8GB → ₹6,400/month
- Manual backups to S3 → ₹1,000/month
- **Total: ₹7,400/month**

#### Schema Design
```sql
-- Campaigns table
CREATE TABLE campaigns (
    id UUID PRIMARY KEY,
    brand_name VARCHAR(255) NOT NULL,
    status VARCHAR(50) NOT NULL,
    objectives JSONB,
    target_audience JSONB,
    budget DECIMAL(12, 2),
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- Content table
CREATE TABLE content (
    id UUID PRIMARY KEY,
    campaign_id UUID REFERENCES campaigns(id),
    content_type VARCHAR(50),
    platform VARCHAR(50),
    text TEXT,
    metadata JSONB,
    compliance_status BOOLEAN,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Analytics table
CREATE TABLE analytics (
    id UUID PRIMARY KEY,
    campaign_id UUID REFERENCES campaigns(id),
    metrics JSONB,
    recorded_at TIMESTAMP DEFAULT NOW()
);

-- Indexes for performance
CREATE INDEX idx_campaigns_status ON campaigns(status);
CREATE INDEX idx_campaigns_created ON campaigns(created_at);
CREATE INDEX idx_content_campaign ON content(campaign_id);
CREATE INDEX idx_analytics_campaign ON analytics(campaign_id);
```

### Cache & State Store: Redis

#### Managed Redis Pricing

**AWS ElastiCache:**
- cache.t3.micro (0.5GB): ₹2,500/month
- cache.t3.small (1.5GB): ₹5,000/month
- **Recommended:** cache.t3.medium (3.2GB) → **₹10,000/month**

**DigitalOcean Managed Redis:**
- 1GB RAM → **₹3,200/month**

**Self-Hosted Redis:**
- DigitalOcean Droplet 4GB → **₹3,200/month**

#### Redis Usage
```python
import redis
import json

redis_client = redis.Redis(
    host='localhost',
    port=6379,
    db=0,
    decode_responses=True
)

# Cache campaign data
def cache_campaign(campaign_id: str, data: dict, ttl: int = 3600):
    redis_client.setex(
        f"campaign:{campaign_id}",
        ttl,
        json.dumps(data)
    )

# Get cached campaign
def get_cached_campaign(campaign_id: str) -> dict:
    data = redis_client.get(f"campaign:{campaign_id}")
    return json.loads(data) if data else None
```

### Vector Database: Pinecone / Weaviate

**Use Cases:**
- Semantic search for similar campaigns
- Influencer matching based on embeddings
- Content recommendation

**Pinecone Pricing:**
- Starter: Free (1M vectors)
- Standard: $70/month (~₹5,800/month)
- **Enterprise:** Custom pricing

**Weaviate (Self-Hosted):**
- 4GB Droplet → **₹3,200/month**

### Object Storage: S3 / DigitalOcean Spaces

**AWS S3:**
- Storage: ₹2/GB/month
- 1TB → **₹2,000/month**

**DigitalOcean Spaces:**
- 250GB included + unlimited egress → **₹400/month**
- Additional storage: ₹1.6/GB

---

## APIs & Integrations

### Social Media APIs

#### Instagram Graph API
- **Cost:** Free
- **Requirements:** Facebook Developer account, Business account
- **Rate Limits:** 200 calls/hour per user

#### YouTube Data API
- **Cost:** Free (with quotas)
- **Quota:** 10,000 units/day (free)
- **Additional:** $0.01/100 units (~₹0.80)

#### LinkedIn Marketing API
- **Cost:** Free for basic access
- **Requirements:** LinkedIn Developer account

#### Twitter API v2
- **Free Tier:** 1,500 tweets/month
- **Basic:** $100/month (~₹8,300/month) - 10,000 tweets/month
- **Pro:** $5,000/month (~₹4,15,000/month) - 1M tweets/month

### Payment Processing (for campaign billing)

#### Razorpay (Indian)
- Transaction fee: 2% + ₹2 per transaction
- No setup fee
- No annual maintenance

#### Stripe (International)
- Transaction fee: 2.9% + ₹2 per transaction
- Better for international clients

### Email Service

#### SendGrid
- Free: 100 emails/day
- Essentials: $19.95/month (~₹1,650/month) - 50,000 emails
- Pro: $89.95/month (~₹7,500/month) - 100,000 emails

#### AWS SES (Cost-Effective)
- $0.10 per 1,000 emails (~₹8)
- 50,000 emails/month → **₹400/month**

### SMS Service (for notifications)

#### Twilio
- India SMS: ₹0.25 per SMS
- 10,000 SMS/month → **₹2,500/month**

#### AWS SNS
- India SMS: ₹0.30 per SMS
- Similar pricing to Twilio

---

## Development Tools

### Version Control: GitHub
- Free for public repos
- Team: $4/user/month (~₹330/user/month)
- **5 developers:** ₹1,650/month

### CI/CD: GitHub Actions
- Free: 2,000 minutes/month
- Additional: $0.008/minute (~₹0.66)
- **Estimate:** ₹2,000/month for moderate usage

### Monitoring & Logging

#### DataDog
- **Pro:** $15/host/month (~₹1,250/host/month)
- **10 hosts:** ₹12,500/month

#### AWS CloudWatch (Cost-Effective)
- **Logs:** ₹0.40/GB ingested
- **Metrics:** ₹0.24/metric/month
- **Estimate:** ₹5,000/month

#### Grafana Cloud (Recommended)
- **Free Tier:** 10K metrics, 50GB logs
- **Pro:** $8/month (~₹660/month) - 100K metrics, 100GB logs
- **Estimate:** ₹2,000/month

### Error Tracking: Sentry
- **Developer:** Free - 5K errors/month
- **Team:** $26/month (~₹2,160/month) - 50K errors/month
- **Business:** $80/month (~₹6,640/month) - 500K errors/month

### APM (Application Performance Monitoring)

#### New Relic
- **Free:** 100GB/month data ingestion
- **Standard:** $0.25/GB (~₹21/GB)
- **Estimate:** ₹3,000/month

---

## Cost Analysis (Indian Market)

### Startup/MVP Configuration (₹50,000 - ₹1,00,000/month)

| Service | Provider | Monthly Cost (₹) |
|---------|----------|------------------|
| Compute | DigitalOcean Droplets | 38,400 |
| Database | PostgreSQL (Self-hosted) | 7,400 |
| Redis Cache | Self-hosted | 3,200 |
| Object Storage | DO Spaces | 400 |
| AI Models | GPT-3.5 Turbo + DALL-E | 45,000 |
| Monitoring | Grafana Cloud | 2,000 |
| Email | AWS SES | 400 |
| SMS | Twilio | 2,500 |
| Error Tracking | Sentry Team | 2,160 |
| CI/CD | GitHub Actions | 2,000 |
| **Total** | | **₹1,03,460/month** |

### Growth Stage (₹2,00,000 - ₹5,00,000/month)

| Service | Provider | Monthly Cost (₹) |
|---------|----------|------------------|
| Compute | AWS ECS Fargate | 1,00,000 |
| Database | AWS RDS PostgreSQL | 18,000 |
| Redis | AWS ElastiCache | 10,000 |
| Object Storage | AWS S3 | 2,000 |
| AI Models | GPT-4 Turbo + Claude | 3,50,000 |
| Vector DB | Pinecone Standard | 5,800 |
| Monitoring | DataDog | 12,500 |
| Email | SendGrid Pro | 7,500 |
| SMS | Twilio | 5,000 |
| Social APIs | Twitter Basic | 8,300 |
| Error Tracking | Sentry Business | 6,640 |
| CI/CD | GitHub Actions | 5,000 |
| **Total** | | **₹5,30,740/month** |

### Enterprise Scale (₹10,00,000+/month)

| Service | Provider | Monthly Cost (₹) |
|---------|----------|------------------|
| Compute | AWS ECS (High availability) | 3,50,000 |
| Database | AWS RDS Multi-AZ | 60,000 |
| Redis | AWS ElastiCache Cluster | 40,000 |
| Object Storage | AWS S3 + CloudFront CDN | 15,000 |
| AI Models | Self-hosted LLMs (A100 GPUs) | 8,50,000 |
| Vector DB | Weaviate Cluster | 25,000 |
| Monitoring | DataDog Enterprise | 50,000 |
| Email | SendGrid Premier | 25,000 |
| SMS | Twilio (High volume) | 15,000 |
| Social APIs | Twitter Pro + others | 50,000 |
| Error Tracking | Sentry Enterprise | 25,000 |
| CI/CD | GitHub Enterprise + Actions | 20,000 |
| Security | AWS WAF + Shield | 30,000 |
| **Total** | | **₹15,55,000/month** |

### Cost Optimization Tips

1. **Use Reserved Instances:**
   - AWS: 30-75% savings with 1-3 year commitment
   - DigitalOcean: No reserved pricing, but already cheaper

2. **Hybrid AI Approach:**
   - Use GPT-3.5 for simple tasks (80% of requests)
   - Use GPT-4 only for complex reasoning (20% of requests)
   - Save 60% on AI costs

3. **Implement Aggressive Caching:**
   - Cache AI responses for similar queries
   - Save 30-40% on API calls

4. **Auto-Scaling:**
   - Scale down during off-hours (nights, weekends)
   - Save 20-30% on compute costs

5. **Use CDN for Static Assets:**
   - CloudFlare (Free tier) or AWS CloudFront
   - Reduce bandwidth costs by 50%

6. **Batch Processing:**
   - Process non-urgent tasks in batches during off-peak hours
   - Use cheaper compute resources

---

## Deployment Architecture

### Multi-Region Setup (High Availability)

```
┌─────────────────────────────────────────────────────────────┐
│                     Route 53 / CloudFlare DNS                │
│                    (Global Load Balancing)                   │
└──────────────────────┬──────────────────────────────────────┘
                       │
        ┌──────────────┴──────────────┐
        │                             │
        ▼                             ▼
┌───────────────────┐         ┌───────────────────┐
│   Mumbai Region   │         │  Bangalore Region │
│   (Primary)       │         │   (Secondary)     │
│                   │         │                   │
│ ┌───────────────┐ │         │ ┌───────────────┐ │
│ │ Load Balancer │ │         │ │ Load Balancer │ │
│ └───────┬───────┘ │         │ └───────┬───────┘ │
│         │         │         │         │         │
│   ┌─────┴─────┐   │         │   ┌─────┴─────┐   │
│   │  API      │   │         │   │  API      │   │
│   │  Gateway  │   │         │   │  Gateway  │   │
│   └─────┬─────┘   │         │   └─────┬─────┘   │
│         │         │         │         │         │
│   ┌─────┴─────┐   │         │   ┌─────┴─────┐   │
│   │Orchestrator│   │         │   │Orchestrator│   │
│   └─────┬─────┘   │         │   └─────┬─────┘   │
│         │         │         │         │         │
│   ┌─────┴─────┐   │         │   ┌─────┴─────┐   │
│   │  Agents   │   │         │   │  Agents   │   │
│   │  (x6)     │   │         │   │  (x6)     │   │
│   └─────┬─────┘   │         │   └─────┬─────┘   │
│         │         │         │         │         │
│   ┌─────┴─────┐   │         │   ┌─────┴─────┐   │
│   │PostgreSQL │   │◄───────────►│PostgreSQL │   │
│   │(Primary)  │   │   Replica   │(Standby)  │   │
│   └───────────┘   │             └───────────┘   │
│                   │                             │
│   ┌───────────┐   │             ┌───────────┐   │
│   │   Redis   │   │             │   Redis   │   │
│   │  Cluster  │   │             │  Cluster  │   │
│   └───────────┘   │             └───────────┘   │
└───────────────────┘             └───────────────┘
```

### Container Orchestration

#### Docker Compose (Development/Small Scale)
```yaml
version: '3.8'

services:
  orchestrator:
    build: ./orchestrator
    ports:
      - "8000:8000"
    environment:
      - REDIS_URL=redis://redis:6379
      - DATABASE_URL=postgresql://postgres:password@db:5432/campaigns
    depends_on:
      - db
      - redis

  content-agent:
    build: ./agents/content
    environment:
      - OPENAI_API_KEY=${OPENAI_API_KEY}
      - REDIS_URL=redis://redis:6379

  research-agent:
    build: ./agents/research
    environment:
      - REDIS_URL=redis://redis:6379

  analytics-agent:
    build: ./agents/analytics
    environment:
      - REDIS_URL=redis://redis:6379

  compliance-agent:
    build: ./agents/compliance
    environment:
      - REDIS_URL=redis://redis:6379

  design-agent:
    build: ./agents/design
    environment:
      - REDIS_URL=redis://redis:6379

  db:
    image: postgres:15
    environment:
      - POSTGRES_PASSWORD=password
      - POSTGRES_DB=campaigns
    volumes:
      - postgres_data:/var/lib/postgresql/data

  redis:
    image: redis:7
    ports:
      - "6379:6379"

volumes:
  postgres_data:
```

#### Kubernetes (Production Scale)
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: orchestrator
spec:
  replicas: 3
  selector:
    matchLabels:
      app: orchestrator
  template:
    metadata:
      labels:
        app: orchestrator
    spec:
      containers:
      - name: orchestrator
        image: your-registry/orchestrator:latest
        ports:
        - containerPort: 8000
        env:
        - name: REDIS_URL
          valueFrom:
            secretKeyRef:
              name: redis-secret
              key: url
        resources:
          requests:
            memory: "2Gi"
            cpu: "1000m"
          limits:
            memory: "4Gi"
            cpu: "2000m"
        livenessProbe:
          httpGet:
            path: /health
            port: 8000
          initialDelaySeconds: 30
          periodSeconds: 10
        readinessProbe:
          httpGet:
            path: /ready
            port: 8000
          initialDelaySeconds: 5
          periodSeconds: 5
```

---

## Security Best Practices

### 1. API Security
- Use API keys with rate limiting
- Implement OAuth 2.0 for user authentication
- HTTPS only (TLS 1.3)
- Input validation and sanitization

### 2. Data Encryption
- At rest: AES-256
- In transit: TLS 1.3
- Database: Encrypted columns for sensitive data

### 3. Secrets Management
- Use AWS Secrets Manager or HashiCorp Vault
- Rotate credentials regularly
- Never commit secrets to git

### 4. Network Security
- VPC with private subnets
- Security groups with least privilege
- WAF for DDoS protection

---

## Recommended Stack for Indian Market

### Budget Option (₹1,00,000/month)
- **Hosting:** DigitalOcean Bangalore
- **AI:** GPT-3.5 Turbo + occasional GPT-4
- **Database:** Self-hosted PostgreSQL
- **Monitoring:** Grafana Cloud Free Tier
- **Best for:** Startups, 100-500 campaigns/month

### Balanced Option (₹3,00,000/month)
- **Hosting:** AWS Mumbai (ap-south-1)
- **AI:** GPT-4 Turbo + Claude Sonnet mix
- **Database:** AWS RDS PostgreSQL
- **Monitoring:** AWS CloudWatch + Sentry
- **Best for:** Growing companies, 1000-5000 campaigns/month

### Premium Option (₹10,00,000+/month)
- **Hosting:** Multi-region AWS (Mumbai + Bangalore)
- **AI:** Self-hosted Llama 3 70B on A100 GPUs
- **Database:** AWS RDS Multi-AZ with read replicas
- **Monitoring:** DataDog Enterprise
- **Best for:** Enterprises, 10,000+ campaigns/month

---

## Version History
- v1.0.0 (2026-01-03): Initial technology stack with Indian pricing
