# Service 4: Influencer Marketing

**Timeline:** 8-12 weeks full cycle (2 weeks planning, 2 weeks sourcing, 4-6 weeks execution, 2 weeks reporting)
**Deliverables:** Campaign strategy, influencer shortlist, contracts, content guidelines, campaign report with EMV calculations

> ⚠️ **REGULATORY REQUIREMENT:** All campaigns must comply with ASCI Guidelines for Influencer Advertising in Digital Media. Disclosure requirements are mandatory and non-negotiable.

---

## Process Flow

### Phase 1: Campaign Strategy (Week 1-2)

| Step | Task | Automation | Description | Stakeholders | Output |
|------|------|------------|-------------|--------------|--------|
| 1.1 | Campaign Brief | **[HYBRID]** | Account Manager documents campaign objectives, target audience, key messages. AI structures brief into standardized template. | Account Manager, AI Agent | Campaign brief |
| 1.2 | Objective Setting | **[HUMAN]** | Strategist defines measurable KPIs: reach, engagement, conversions, EMV targets aligned with business goals. | Strategist | KPI framework |
| 1.3 | Budget Planning | **[HYBRID]** | AI models influencer tier allocation based on objectives. Finance approves budget structure. | AI Agent, Finance | Budget allocation |
| 1.4 | Platform Selection | **[HUMAN]** | Strategist recommends platforms (Instagram, YouTube, LinkedIn) based on audience demographics and campaign type. | Strategist | Platform recommendation |
| 1.5 | Timeline Definition | **[HYBRID]** | AI generates project timeline with milestones. Account Manager validates against client requirements. | AI Agent, Account Manager | Project timeline |

### Phase 2: Influencer Sourcing (Week 2-4)

| Step | Task | Automation | Description | Stakeholders | Output |
|------|------|------------|-------------|--------------|--------|
| 2.1 | Database Search | **[FULL-AUTO]** | AI queries Qoruz database with targeting parameters: niche, location, follower range, engagement rate, language. | AI Agent | Initial candidate list |
| 2.2 | Fake Follower Detection | **[FULL-AUTO]** | AI analyzes follower authenticity using engagement patterns, follower growth velocity, and comment quality signals. | AI Agent | Authenticity scores |
| 2.3 | Engagement Analysis | **[FULL-AUTO]** | AI calculates true engagement rates, audience overlap with brand, and historical campaign performance metrics. | AI Agent | Engagement analysis |
| 2.4 | Brand Fit Assessment | **[HUMAN]** | Influencer Specialist reviews shortlist for brand alignment, content quality, values fit, and potential reputation risks. | Specialist | Brand fit assessment |
| 2.5 | Shortlist Presentation | **[HUMAN]** | Account Manager presents top 10-15 influencer profiles to client with performance data and rate cards. | Account Manager, Client | Approved shortlist |

### Phase 3: Negotiation & Onboarding (Week 3-4)

| Step | Task | Automation | Description | Stakeholders | Output |
|------|------|------------|-------------|--------------|--------|
| 3.1 | Rate Negotiation | **[HUMAN]** | Influencer Specialist negotiates rates within budget parameters. Documents final terms and deliverables. | Specialist | Negotiated terms |
| 3.2 | Contract Drafting | **[HYBRID]** | AI generates contract from template with negotiated terms. Legal reviews for compliance. DPDP consent clauses mandatory. | AI Agent, Legal | Draft contracts |
| 3.3 | ASCI Compliance Brief | **[HYBRID]** | AI generates disclosure requirements document. Specialist conducts mandatory compliance briefing with each influencer. | AI Agent, Specialist | Compliance brief |
| 3.4 | Content Guidelines | **[HYBRID]** | AI drafts brand guidelines for influencer content. Creative Director customizes messaging framework and dos/don'ts. | AI Agent, Creative Director | Content guidelines |
| 3.5 | Deliverables Schedule | **[FULL-AUTO]** | AI generates content calendar with submission, review, and publishing deadlines per influencer. | AI Agent | Deliverables calendar |

### Phase 4: Campaign Execution (Week 4-10)

| Step | Task | Automation | Description | Stakeholders | Output |
|------|------|------------|-------------|--------------|--------|
| 4.1 | Content Creation | **[HUMAN]** | Influencers create content per guidelines. Agency provides creative assets and talking points as needed. | Influencers | Draft content |
| 4.2 | Draft Review | **[HYBRID]** | AI pre-screens for brand guideline compliance and ASCI disclosure presence. Human reviews creative quality and messaging. | AI Agent, Specialist | Review feedback |
| 4.3 | ASCI Compliance Check | **[FULL-AUTO]** | AI validates disclosure placement per ASCI rules: timing (visible for required duration), format (acceptable labels), and placement (not buried). | AI Agent | Compliance status |
| 4.4 | Publishing Approval | **[HUMAN]** | Account Manager grants final approval for content to go live. Client approval required for high-visibility influencers. | Account Manager, Client | Publishing approval |
| 4.5 | Live Monitoring | **[HYBRID]** | AI monitors published content for engagement, comments sentiment, and potential issues. Human handles escalations. | AI Agent, Specialist | Monitoring alerts |

### Phase 5: Measurement & Reporting (Week 10-12)

| Step | Task | Automation | Description | Stakeholders | Output |
|------|------|------------|-------------|--------------|--------|
| 5.1 | Performance Tracking | **[FULL-AUTO]** | AI aggregates performance data across all influencers: reach, impressions, engagement, clicks, conversions. | AI Agent | Performance data |
| 5.2 | EMV Calculation | **[FULL-AUTO]** | AI calculates Earned Media Value using industry-standard multipliers adjusted for Indian market rates. | AI Agent | EMV report |
| 5.3 | Sentiment Analysis | **[FULL-AUTO]** | AI analyzes comment sentiment across all campaign posts. Identifies brand perception shifts and key themes. | AI Agent | Sentiment analysis |
| 5.4 | Campaign Report | **[HYBRID]** | AI compiles comprehensive report with visualizations. Account Manager adds strategic narrative and recommendations. | AI Agent, Account Manager | Campaign report |
| 5.5 | ROI Assessment | **[HUMAN]** | Strategist evaluates campaign against objectives. Provides recommendations for future influencer partnerships. | Strategist | ROI assessment |

---

## Flowchart

```mermaid
flowchart TB
    subgraph Strategy["Phase 1: Campaign Strategy"]
        A1[Campaign Brief<br/>🟡 HYBRID] --> A2[Objective Setting<br/>🔴 HUMAN]
        A2 --> A3[Budget Planning<br/>🟡 HYBRID]
        A3 --> A4[Platform Selection<br/>🔴 HUMAN]
        A4 --> A5[Timeline Definition<br/>🟡 HYBRID]
    end

    subgraph Sourcing["Phase 2: Influencer Sourcing"]
        B1[Database Search<br/>🟢 FULL-AUTO] --> B2[Fake Follower Check<br/>🟢 FULL-AUTO]
        B2 --> B3[Engagement Analysis<br/>🟢 FULL-AUTO]
        B3 --> B4[Brand Fit Assessment<br/>🔴 HUMAN]
        B4 --> B5[Shortlist Presentation<br/>🔴 HUMAN]
        B5 --> B6{Client Approved?}
        B6 -->|No| B1
        B6 -->|Yes| C1
    end

    subgraph Contracting["Phase 3: Contracting"]
        C1[Rate Negotiation<br/>🔴 HUMAN] --> C2[Contract Drafting<br/>🟡 HYBRID]
        C2 --> C3[ASCI Compliance Brief<br/>🟡 HYBRID]
        C3 --> C4[Content Guidelines<br/>🟡 HYBRID]
        C4 --> C5[Deliverables Schedule<br/>🟢 FULL-AUTO]
    end

    subgraph Execution["Phase 4: Campaign Execution"]
        D1[Content Creation<br/>🔴 HUMAN] --> D2[Draft Review<br/>🟡 HYBRID]
        D2 --> D3{ASCI Compliant?}
        D3 -->|No| D1
        D3 -->|Yes| D4[Publishing Approval<br/>🔴 HUMAN]
        D4 --> D5[Live Monitoring<br/>🟡 HYBRID]
    end

    subgraph Reporting["Phase 5: Measurement"]
        E1[Performance Tracking<br/>🟢 FULL-AUTO] --> E2[EMV Calculation<br/>🟢 FULL-AUTO]
        E2 --> E3[Sentiment Analysis<br/>🟢 FULL-AUTO]
        E3 --> E4[Campaign Report<br/>🟡 HYBRID]
        E4 --> E5[ROI Assessment<br/>🔴 HUMAN]
    end

    A5 --> B1
    C5 --> D1
    D5 --> E1

    style Strategy fill:#E8F6F3
    style Sourcing fill:#FEF9E7
    style Contracting fill:#F5EEF8
    style Execution fill:#EBF5FB
    style Reporting fill:#FDEDEC
```

---

## ASCI Compliance Requirements

| Content Type | Disclosure Requirement | Placement Rules |
|--------------|------------------------|-----------------|
| **Video < 15 seconds** | Disclosure visible for minimum 3 seconds | Prominent position, readable font |
| **Video 15s - 2 minutes** | Disclosure visible for 1/3rd of video duration | Superimposed on video, not just in description |
| **Video > 2 minutes** | Disclosure visible during entire brand mention section | Clear visual indicator during sponsored segments |
| **Live Streams** | Announce at beginning and end; add to caption | Verbal and written disclosure |
| **Text Posts** | Disclosure before consumer reads the post | First line or before main content |
| **Image-only Posts** | Superimposed on image | Cannot be only in caption |
| **Stories (24-hr content)** | Same rules as video by duration | Must be visible in story frame |

**Acceptable Disclosure Labels:** "Advertisement", "Ad", "Sponsored", "Collaboration", "Partnership", "Employee", "Free gift", "Affiliate"

**Prohibited Practices:**
- Disclosure buried in hashtags
- Disclosure placed only in bio
- Disclosure at end of post requiring scroll
- Disclosure requiring "More" click to see
- Ambiguous terms like "Thanks to [Brand]" without clear ad label

---

## AI Automation Opportunities

| Process Step | Automation Level | Recommended Tools | Estimated Time Savings |
|--------------|------------------|-------------------|------------------------|
| Database Search | **[FULL-AUTO]** | Qoruz API, Influence.co, Upfluence | 90% (8 hrs → 0.75 hrs) |
| Fake Follower Detection | **[FULL-AUTO]** | Qoruz Creator Authority Score, HypeAuditor, Modash | 95% (4 hrs → 0.2 hrs) |
| Engagement Analysis | **[FULL-AUTO]** | Qoruz analytics, custom engagement calculators | 85% (6 hrs → 1 hr) |
| ASCI Compliance Check | **[FULL-AUTO]** | Custom AI agent with ASCI rules, computer vision for disclosure detection | 80% (3 hrs → 0.5 hrs) |
| EMV Calculation | **[FULL-AUTO]** | Industry EMV calculators, custom formulas | 95% (2 hrs → 0.1 hrs) |
| Performance Tracking | **[FULL-AUTO]** | Platform APIs, aggregation dashboards | 90% (10 hrs → 1 hr) |
| Brand Fit Assessment | **[HUMAN]** | N/A - Requires judgment on values alignment | 0% |
| Rate Negotiation | **[HUMAN]** | N/A - Requires relationship and business judgment | 0% |

---

[← Back to Main Documentation](../OPERATIONAL_PROCESS_DOCUMENTATION.md)
