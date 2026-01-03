"""
Example Usage of AI Agent System
Demonstrates how to use the multi-agent system for influencer marketing campaigns
"""

import asyncio
import sys
sys.path.append('..')

from agents.orchestrator_agent import OrchestratorAgent
from agents.content_agent import ContentAgent
from agents.research_agent import ResearchAgent
from agents.analytics_agent import AnalyticsAgent
from agents.compliance_agent import ComplianceAgent
from agents.design_agent import DesignAgent


async def example_1_full_campaign_creation():
    """
    Example 1: Create a complete influencer marketing campaign
    """
    print("\n" + "="*80)
    print("EXAMPLE 1: Full Campaign Creation")
    print("="*80 + "\n")

    # Initialize orchestrator
    orchestrator = OrchestratorAgent()

    # Initialize and register specialized agents
    content_agent = ContentAgent()
    research_agent = ResearchAgent()
    analytics_agent = AnalyticsAgent()
    compliance_agent = ComplianceAgent()
    design_agent = DesignAgent()

    orchestrator.register_agent("content", content_agent)
    orchestrator.register_agent("research", research_agent)
    orchestrator.register_agent("analytics", analytics_agent)
    orchestrator.register_agent("compliance", compliance_agent)
    orchestrator.register_agent("design", design_agent)

    # Define campaign parameters
    campaign_task = {
        "task_type": "campaign_creation",
        "brand_name": "EcoBeauty",
        "industry": "beauty",
        "objectives": ["brand_awareness", "product_launch", "engagement"],
        "platform": "instagram",
        "target_audience": {
            "age_range": "25-34",
            "gender": "female",
            "interests": ["beauty", "sustainability", "skincare"],
            "location": ["Mumbai", "Delhi", "Bangalore"]
        },
        "budget": 500000,  # ₹5 lakhs
        "brand_guidelines": {
            "voice": "friendly and authentic",
            "tone": "professional yet approachable",
            "keywords": ["natural", "sustainable", "cruelty-free"],
            "prohibitions": ["synthetic", "chemicals"]
        },
        "brand_assets": {
            "colors": ["#2ECC71", "#27AE60", "#F39C12", "#E8F8F5"],
            "fonts": ["Montserrat", "Open Sans"]
        }
    }

    # Execute campaign creation
    print("🚀 Starting campaign creation...\n")
    result = await orchestrator.process_task(campaign_task)

    if result["status"] == "success":
        campaign_data = result["result"]
        print(f"✅ Campaign created successfully!")
        print(f"Campaign ID: {campaign_data['campaign_id']}\n")

        # Display deliverables
        deliverables = campaign_data.get("deliverables", {})

        print("📊 Research Insights:")
        research = deliverables.get("research", {})
        if research:
            print(f"  - Market Growth Rate: {research.get('market', {}).get('findings', {}).get('growth_rate', 'N/A')}")
            print(f"  - Influencers Discovered: {len(research.get('influencer', {}).get('findings', {}).get('influencers', []))}")

        print("\n✍️ Generated Content:")
        content = deliverables.get("content", {})
        if content and content.get("content", {}).get("primary"):
            print(f"  {content['content']['primary'][:150]}...")

        print("\n✅ Compliance Status:")
        compliance = deliverables.get("compliance", {})
        if compliance:
            print(f"  Status: {compliance.get('compliance_status', 'Unknown')}")
            print(f"  Risk Level: {compliance.get('risk_level', 'Unknown')}")

        print("\n🎨 Design Assets:")
        design = deliverables.get("design", {})
        if design:
            print(f"  Design URL: {design.get('design_url', 'N/A')}")
            print(f"  Variations: {len(design.get('variations', []))}")

        print("\n📈 Analytics Prediction:")
        analytics = deliverables.get("analytics", {})
        if analytics and analytics.get("predictions"):
            pred = analytics["predictions"]
            print(f"  Expected Reach: {pred.get('expected_reach', {}).get('value', 'N/A'):,}")
            print(f"  Expected Engagement Rate: {pred.get('expected_engagement_rate', {}).get('value', 'N/A')}%")
            print(f"  Estimated ROI: {pred.get('estimated_roi', {}).get('value', 'N/A')}%")

    else:
        print(f"❌ Campaign creation failed: {result.get('error')}")

    print("\n" + "="*80 + "\n")


async def example_2_content_generation_only():
    """
    Example 2: Generate content with compliance check
    """
    print("\n" + "="*80)
    print("EXAMPLE 2: Content Generation with Compliance Check")
    print("="*80 + "\n")

    # Initialize agents
    orchestrator = OrchestratorAgent()
    content_agent = ContentAgent()
    compliance_agent = ComplianceAgent()

    orchestrator.register_agent("content", content_agent)
    orchestrator.register_agent("compliance", compliance_agent)

    # Content generation task
    content_task = {
        "task_type": "content_generation",
        "content_type": "post",
        "platform": "instagram",
        "brand_name": "FitLife",
        "campaign_objective": "engagement",
        "target_audience": {
            "interests": ["fitness", "health", "wellness"]
        }
    }

    print("✍️ Generating content...\n")
    result = await orchestrator.process_task(content_task)

    if result["status"] == "success":
        content = result["result"].get("content", {})
        compliance = result["result"].get("compliance", {})

        print("Generated Content:")
        print(f"{content.get('content', {}).get('primary', 'N/A')}\n")

        print("Compliance Check:")
        print(f"  Status: {compliance.get('compliance_status', 'Unknown')}")
        print(f"  Approved: {compliance.get('approved', False)}")

        if compliance.get('violations'):
            print("\n  Violations:")
            for v in compliance['violations']:
                print(f"    - {v.get('message', 'N/A')}")

    print("\n" + "="*80 + "\n")


async def example_3_influencer_research():
    """
    Example 3: Research and discover influencers
    """
    print("\n" + "="*80)
    print("EXAMPLE 3: Influencer Discovery Research")
    print("="*80 + "\n")

    # Initialize research agent
    research_agent = ResearchAgent()

    # Research task
    research_task = {
        "research_type": "influencer",
        "parameters": {
            "platforms": ["instagram", "youtube"],
            "target_audience": {
                "age_range": "18-34",
                "interests": ["fashion", "lifestyle"],
                "location": "India"
            }
        }
    }

    print("🔍 Discovering influencers...\n")
    result = await research_agent.process_task(research_task)

    if result["status"] == "success":
        findings = result["result"].get("findings", {})
        influencers = findings.get("influencers", [])

        print(f"Found {len(influencers)} matching influencers:\n")

        for i, influencer in enumerate(influencers[:3], 1):
            print(f"{i}. {influencer.get('name', 'Unknown')}")
            print(f"   Platform: {influencer.get('platform', 'N/A')}")
            print(f"   Followers: {influencer.get('followers', 'N/A')}")
            print(f"   Engagement Rate: {influencer.get('engagement_rate', 'N/A')}")
            print(f"   Authenticity Score: {influencer.get('authenticity_score', 'N/A')}")
            print(f"   Estimated Cost: {influencer.get('estimated_cost', 'N/A')}")
            print()

    print("="*80 + "\n")


async def example_4_analytics_prediction():
    """
    Example 4: Predict campaign performance
    """
    print("\n" + "="*80)
    print("EXAMPLE 4: Campaign Performance Prediction")
    print("="*80 + "\n")

    # Initialize analytics agent
    analytics_agent = AnalyticsAgent()

    # Analytics task
    analytics_task = {
        "analysis_type": "prediction",
        "content": {
            "text": "Check out this amazing product! #ad",
            "type": "video"
        },
        "target_audience": {
            "size": 100000,
            "engagement_history": "high"
        }
    }

    print("📊 Predicting campaign performance...\n")
    result = await analytics_agent.process_task(analytics_task)

    if result["status"] == "success":
        predictions = result["result"].get("predictions", {})

        print("Performance Predictions:\n")

        for metric, data in predictions.items():
            if isinstance(data, dict):
                value = data.get('value', 'N/A')
                ci = data.get('confidence_interval', {})
                confidence = data.get('confidence_level', 0)

                print(f"{metric.replace('_', ' ').title()}:")
                print(f"  Predicted: {value:,}" if isinstance(value, int) else f"  Predicted: {value}")
                print(f"  Range: {ci.get('lower', 'N/A'):,} - {ci.get('upper', 'N/A'):,}")
                print(f"  Confidence: {confidence*100:.0f}%")
                print()

    print("="*80 + "\n")


async def example_5_compliance_check():
    """
    Example 5: Standalone compliance check
    """
    print("\n" + "="*80)
    print("EXAMPLE 5: ASCI Compliance Check")
    print("="*80 + "\n")

    # Initialize compliance agent
    compliance_agent = ComplianceAgent()

    # Test content WITHOUT disclosure (should fail)
    print("Test 1: Content without disclosure (should fail)\n")

    bad_content = {
        "compliance_check_type": "asci",
        "content": {
            "text": "Loving this new product! It's amazing and has changed my life completely. You should definitely try it! Use code SAVE20 for discount."
        },
        "platform": "instagram"
    }

    result1 = await compliance_agent.process_task(bad_content)

    if result1["status"] == "success":
        check = result1["result"]
        print(f"Compliance Status: {check.get('compliance_status', 'Unknown')}")
        print(f"Approved: {check.get('approved', False)}")

        if check.get('violations'):
            print("\nViolations Found:")
            for v in check['violations']:
                print(f"  - [{v.get('severity', 'unknown')}] {v.get('message', 'N/A')}")

    # Test content WITH disclosure (should pass)
    print("\n" + "-"*80)
    print("\nTest 2: Content with proper disclosure (should pass)\n")

    good_content = {
        "compliance_check_type": "asci",
        "content": {
            "text": "Excited to partner with Brand! #ad\n\nThis product has been great for my routine. The quality is excellent and I've seen positive results. Check it out! #sponsored #brandpartner"
        },
        "platform": "instagram"
    }

    result2 = await compliance_agent.process_task(good_content)

    if result2["status"] == "success":
        check = result2["result"]
        print(f"Compliance Status: {check.get('compliance_status', 'Unknown')}")
        print(f"Approved: {check.get('approved', False)}")

        if not check.get('violations'):
            print("\n✅ No violations found! Content is compliant.")

    print("\n" + "="*80 + "\n")


async def main():
    """
    Run all examples
    """
    print("\n" + "="*80)
    print(" "*20 + "AI AGENT SYSTEM - EXAMPLES")
    print("="*80)

    # Run examples
    await example_1_full_campaign_creation()
    await example_2_content_generation_only()
    await example_3_influencer_research()
    await example_4_analytics_prediction()
    await example_5_compliance_check()

    print("\n" + "="*80)
    print(" "*25 + "EXAMPLES COMPLETED")
    print("="*80 + "\n")


if __name__ == "__main__":
    # Run examples
    asyncio.run(main())
