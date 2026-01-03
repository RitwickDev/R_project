"""
Content Agent
Specialized in creating, optimizing, and managing marketing content for influencer campaigns
"""

from typing import Dict, Any, List
import logging
import random

import sys
sys.path.append('..')

from core.base_agent import RetryableAgent, AgentCapability

logger = logging.getLogger(__name__)


class ContentAgent(RetryableAgent):
    """
    Content Agent - Specialized in content creation and optimization.

    Responsibilities:
    - Generate posts, captions, scripts, hashtags
    - Brand voice alignment
    - Platform optimization
    - A/B testing variants
    - Localization
    """

    def __init__(self, agent_id: str = None, config: Dict[str, Any] = None):
        super().__init__(agent_id, config)
        self.openai_api_key = config.get('openai_api_key') if config else None
        logger.info(f"Content Agent {self.agent_id} initialized")

    @property
    def agent_name(self) -> str:
        return "ContentAgent"

    @property
    def capabilities(self) -> List[AgentCapability]:
        return [AgentCapability.CONTENT_GENERATION]

    @property
    def version(self) -> str:
        return "1.0.0"

    async def validate_input(self, task: Dict[str, Any]) -> bool:
        """Validate content generation input"""
        required_fields = ['content_type', 'platform']

        for field in required_fields:
            if field not in task:
                raise ValueError(f"Missing required field: {field}")

        return True

    async def execute(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """
        Execute content generation.

        Args:
            task: Content generation parameters

        Returns:
            Generated content
        """
        content_type = task.get('content_type')
        platform = task.get('platform')

        logger.info(f"Generating {content_type} for {platform}")

        # In production, this would call OpenAI API or similar
        # For now, generating sample content
        if content_type == 'post':
            return await self._generate_post(task)
        elif content_type == 'caption':
            return await self._generate_caption(task)
        elif content_type == 'script':
            return await self._generate_script(task)
        else:
            raise ValueError(f"Unsupported content type: {content_type}")

    async def _generate_post(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """Generate social media post"""
        platform = task.get('platform', 'instagram')
        brand_guidelines = task.get('brand_guidelines', {})
        campaign_objective = task.get('campaign_objective', 'engagement')
        brand = task.get('brand_name', 'Brand')

        # Simulate AI-generated content (in production, use OpenAI API)
        content_variants = [
            f"Excited to share my experience with {brand}! 🎉 #ad\n\nThis product has been a game-changer for my daily routine. The quality is outstanding and I couldn't be happier with the results.\n\nCheck it out and let me know what you think! 💬",

            f"New week, new favorites! #ad\n\nI've been using {brand} products for a while now, and I'm genuinely impressed. The attention to detail and quality really shows.\n\nSwipe to see my top picks! 👉",

            f"Let's talk about {brand}! #ad\n\nAs someone who's tried countless products in this space, I can confidently say this stands out. Here's why:\n\n✅ Amazing quality\n✅ Great value\n✅ Visible results\n\nHave you tried it? Share your experience below! 👇"
        ]

        # Platform-specific hashtags
        hashtag_sets = {
            'instagram': ['#ad', '#sponsored', '#brandpartner', '#influencermarketing', '#productreview'],
            'linkedin': ['#ad', '#partnership', '#professionalrecommendation'],
            'twitter': ['#ad', '#sponsored'],
            'youtube': ['#ad', '#sponsoredvideo', '#partnered']
        }

        primary_content = random.choice(content_variants)
        hashtags = hashtag_sets.get(platform, ['#ad'])

        return {
            "content": {
                "primary": primary_content,
                "variations": content_variants,
                "hashtags": hashtags[:5],
                "cta": "Check it out and let me know what you think! 👇"
            },
            "metadata": {
                "word_count": len(primary_content.split()),
                "character_count": len(primary_content),
                "reading_level": "easy",
                "sentiment_score": 0.85,
                "platform": platform,
                "compliance_ready": True
            },
            "recommendations": [
                "Consider adding product image or video",
                "Post during peak engagement hours (7-9 PM IST)",
                "Use Instagram Stories for additional reach"
            ]
        }

    async def _generate_caption(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """Generate caption for image/video"""
        platform = task.get('platform', 'instagram')
        brand = task.get('brand_name', 'Brand')

        caption = f"Living my best life with {brand}! ✨ #ad\n\nThis has quickly become my go-to, and I can't recommend it enough. The results speak for themselves! 📸\n\nWhat's your favorite {brand} product? Let me know! 💕"

        return {
            "content": {
                "primary": caption,
                "variations": [caption],
                "hashtags": ['#ad', f'#{brand}', '#sponsored', '#influencer'],
                "cta": "Double tap if you agree! ❤️"
            },
            "metadata": {
                "character_count": len(caption),
                "platform": platform
            },
            "recommendations": []
        }

    async def _generate_script(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """Generate video script"""
        brand = task.get('brand_name', 'Brand')

        script = f"""
[INTRO - 0:00-0:05]
Hey everyone! Today I'm excited to share something special with you.

[HOOK - 0:05-0:10]
This video is sponsored by {brand}, and I genuinely can't wait to tell you about it. #ad

[MAIN CONTENT - 0:10-1:30]
I've been using {brand} for the past few weeks, and here's what I've discovered...

[Feature 1 - 0:10-0:30]
First, the quality is exceptional. You can immediately tell this is a premium product.

[Feature 2 - 0:30-0:50]
Second, it's incredibly user-friendly. Even if you're new to this, you'll find it easy to use.

[Feature 3 - 0:50-1:10]
And finally, the results are visible. I noticed a difference within the first week.

[PERSONAL EXPERIENCE - 1:10-1:30]
For me, the biggest benefit has been... [personal story]

[CTA - 1:30-1:45]
If you want to try it, I've got a special discount code for you: SAVE20

Link is in the description below!

[OUTRO - 1:45-2:00]
Thanks again to {brand} for sponsoring this video. Let me know if you have questions in the comments!

Don't forget to like and subscribe. See you next time! 👋
"""

        return {
            "content": {
                "primary": script,
                "variations": [script],
                "hashtags": ['#ad', '#sponsored', f'#{brand}'],
                "cta": "Link in description with code SAVE20"
            },
            "metadata": {
                "estimated_duration": "2:00",
                "word_count": len(script.split()),
                "platform": "youtube"
            },
            "recommendations": [
                "Add B-roll footage during feature descriptions",
                "Show before/after results if applicable",
                "Include on-screen text for key points",
                "Add timestamp chapters in description"
            ]
        }

    async def generate_variations(self, base_content: str, count: int = 3) -> List[str]:
        """
        Generate content variations for A/B testing.

        Args:
            base_content: Original content
            count: Number of variations

        Returns:
            List of content variations
        """
        # In production, use AI to generate meaningful variations
        # For now, returning sample variations
        variations = [base_content]

        for i in range(count - 1):
            variation = base_content.replace("exciting", ["amazing", "incredible", "fantastic"][i % 3])
            variations.append(variation)

        return variations

    async def localize_content(self, content: str, language: str) -> str:
        """
        Localize content for regional markets.

        Args:
            content: Original content
            language: Target language

        Returns:
            Localized content
        """
        # In production, use translation API
        # For now, adding language indicator
        if language == 'hindi':
            return f"{content}\n\n[Hindi translation would be added here]"
        elif language == 'tamil':
            return f"{content}\n\n[Tamil translation would be added here]"
        else:
            return content

    async def optimize_for_platform(self, content: str, platform: str) -> Dict[str, Any]:
        """
        Optimize content for specific platform requirements.

        Args:
            content: Original content
            platform: Target platform

        Returns:
            Optimized content with platform-specific recommendations
        """
        platform_specs = {
            'instagram': {
                'max_caption': 2200,
                'recommended_caption': 150,
                'max_hashtags': 30,
                'recommended_hashtags': 10,
                'image_ratio': '1:1 or 4:5'
            },
            'twitter': {
                'max_caption': 280,
                'recommended_hashtags': 3,
                'image_ratio': '16:9'
            },
            'linkedin': {
                'max_caption': 3000,
                'recommended_caption': 600,
                'recommended_hashtags': 5,
                'image_ratio': '1.91:1'
            },
            'youtube': {
                'max_description': 5000,
                'recommended_title': 70,
                'image_ratio': '16:9'
            }
        }

        specs = platform_specs.get(platform, {})

        # Truncate if needed
        max_length = specs.get('max_caption', len(content))
        if len(content) > max_length:
            content = content[:max_length - 3] + '...'

        return {
            "optimized_content": content,
            "platform_specs": specs,
            "meets_requirements": True
        }
