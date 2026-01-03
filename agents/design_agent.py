"""
Design Agent
Creates visual content, designs, and creative assets for campaigns
"""

from typing import Dict, Any, List
import logging
import random

import sys
sys.path.append('..')

from core.base_agent import RetryableAgent, AgentCapability

logger = logging.getLogger(__name__)


class DesignAgent(RetryableAgent):
    """
    Design Agent - Specialized in visual content creation.

    Responsibilities:
    - Visual content creation
    - Brand asset management
    - Template generation
    - Image optimization
    - Color scheme selection
    - Typography management
    """

    # Platform-specific image dimensions
    PLATFORM_SPECS = {
        'instagram': {
            'post_square': {'width': 1080, 'height': 1080, 'ratio': '1:1'},
            'post_portrait': {'width': 1080, 'height': 1350, 'ratio': '4:5'},
            'story': {'width': 1080, 'height': 1920, 'ratio': '9:16'},
            'reel': {'width': 1080, 'height': 1920, 'ratio': '9:16'}
        },
        'youtube': {
            'thumbnail': {'width': 1280, 'height': 720, 'ratio': '16:9'},
            'banner': {'width': 2560, 'height': 1440, 'ratio': '16:9'},
            'short': {'width': 1080, 'height': 1920, 'ratio': '9:16'}
        },
        'linkedin': {
            'post': {'width': 1200, 'height': 627, 'ratio': '1.91:1'},
            'banner': {'width': 1584, 'height': 396, 'ratio': '4:1'}
        },
        'twitter': {
            'post': {'width': 1200, 'height': 675, 'ratio': '16:9'},
            'header': {'width': 1500, 'height': 500, 'ratio': '3:1'}
        }
    }

    def __init__(self, agent_id: str = None, config: Dict[str, Any] = None):
        super().__init__(agent_id, config)
        logger.info(f"Design Agent {self.agent_id} initialized")

    @property
    def agent_name(self) -> str:
        return "DesignAgent"

    @property
    def capabilities(self) -> List[AgentCapability]:
        return [AgentCapability.DESIGN]

    @property
    def version(self) -> str:
        return "1.0.0"

    async def validate_input(self, task: Dict[str, Any]) -> bool:
        """Validate design input"""
        required_fields = ['design_type', 'platform']

        for field in required_fields:
            if field not in task:
                raise ValueError(f"Missing required field: {field}")

        return True

    async def execute(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """
        Execute design creation.

        Args:
            task: Design parameters

        Returns:
            Design result with specifications
        """
        design_type = task.get('design_type')
        platform = task.get('platform')

        logger.info(f"Creating {design_type} for {platform}")

        if design_type in ['social_post', 'post']:
            return await self._create_social_post(task)
        elif design_type == 'banner':
            return await self._create_banner(task)
        elif design_type == 'thumbnail':
            return await self._create_thumbnail(task)
        elif design_type == 'infographic':
            return await self._create_infographic(task)
        else:
            raise ValueError(f"Unsupported design type: {design_type}")

    async def _create_social_post(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """Create social media post design"""
        platform = task.get('platform', 'instagram')
        content = task.get('content', {})
        brand_assets = task.get('brand_assets', {})

        # Get platform specifications
        post_type = task.get('post_type', 'post_square')
        specs = self.PLATFORM_SPECS.get(platform, {}).get(post_type, {
            'width': 1080,
            'height': 1080,
            'ratio': '1:1'
        })

        # Generate design specifications
        design_id = f"design_{random.randint(1000, 9999)}"

        # Color palette generation (in production, use AI or brand guidelines)
        color_palette = self._generate_color_palette(brand_assets)

        # Typography selection
        typography = self._select_typography(brand_assets)

        # Layout composition
        layout = self._create_layout(content, specs)

        # Simulate design generation (in production, use Canva API, DALL-E, etc.)
        return {
            "design_url": f"https://storage.example.com/designs/{design_id}.jpg",
            "variations": [
                f"https://storage.example.com/designs/{design_id}_v1.jpg",
                f"https://storage.example.com/designs/{design_id}_v2.jpg",
                f"https://storage.example.com/designs/{design_id}_v3.jpg"
            ],
            "assets": {
                "source_file": f"https://storage.example.com/designs/{design_id}_source.psd",
                "formats": ["JPG", "PNG", "WebP"]
            },
            "specifications": {
                "dimensions": {
                    "width": specs['width'],
                    "height": specs['height'],
                    "ratio": specs['ratio']
                },
                "file_size": f"{random.randint(200, 800)}KB",
                "color_palette": color_palette,
                "fonts_used": typography,
                "design_elements": layout
            },
            "accessibility": {
                "color_contrast_ratio": round(random.uniform(4.5, 7.5), 1),
                "wcag_compliant": True,
                "alt_text": self._generate_alt_text(content)
            },
            "platform_optimized": True,
            "brand_consistent": True
        }

    async def _create_banner(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """Create banner design"""
        platform = task.get('platform', 'youtube')
        brand_assets = task.get('brand_assets', {})

        specs = self.PLATFORM_SPECS.get(platform, {}).get('banner', {
            'width': 2560,
            'height': 1440,
            'ratio': '16:9'
        })

        design_id = f"banner_{random.randint(1000, 9999)}"

        return {
            "design_url": f"https://storage.example.com/designs/{design_id}.jpg",
            "variations": [
                f"https://storage.example.com/designs/{design_id}_v1.jpg"
            ],
            "specifications": {
                "dimensions": specs,
                "file_size": f"{random.randint(400, 1200)}KB",
                "color_palette": self._generate_color_palette(brand_assets)
            },
            "accessibility": {
                "color_contrast_ratio": 5.2,
                "wcag_compliant": True,
                "alt_text": "Brand banner image"
            }
        }

    async def _create_thumbnail(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """Create video thumbnail"""
        platform = task.get('platform', 'youtube')
        content = task.get('content', {})

        specs = self.PLATFORM_SPECS.get(platform, {}).get('thumbnail', {
            'width': 1280,
            'height': 720,
            'ratio': '16:9'
        })

        design_id = f"thumb_{random.randint(1000, 9999)}"

        return {
            "design_url": f"https://storage.example.com/designs/{design_id}.jpg",
            "variations": [
                f"https://storage.example.com/designs/{design_id}_v1.jpg",
                f"https://storage.example.com/designs/{design_id}_v2.jpg"
            ],
            "specifications": {
                "dimensions": specs,
                "file_size": f"{random.randint(150, 400)}KB",
                "optimized_for_mobile": True
            },
            "accessibility": {
                "alt_text": self._generate_alt_text(content),
                "text_overlay": content.get('text', '')[:50]
            },
            "recommendations": [
                "Use high-contrast text for readability",
                "Include faces for higher click-through rates",
                "Test thumbnail at small sizes (mobile view)"
            ]
        }

    async def _create_infographic(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """Create infographic design"""
        data = task.get('data', {})

        design_id = f"infographic_{random.randint(1000, 9999)}"

        return {
            "design_url": f"https://storage.example.com/designs/{design_id}.jpg",
            "specifications": {
                "dimensions": {
                    "width": 1080,
                    "height": 1920,  # Tall format for scrolling
                    "ratio": '9:16'
                },
                "sections": len(data.get('data_points', [])),
                "file_size": f"{random.randint(500, 1500)}KB"
            },
            "accessibility": {
                "alt_text": "Infographic showing campaign statistics",
                "data_table_alternative": "Available",
                "color_blind_safe": True
            }
        }

    def _generate_color_palette(self, brand_assets: Dict[str, Any]) -> List[str]:
        """Generate or extract color palette from brand assets"""
        # Check if brand colors are provided
        if brand_assets.get('colors'):
            return brand_assets['colors'][:5]

        # Generate complementary palette (in production, use color theory algorithms)
        palettes = [
            ['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A', '#98D8C8'],
            ['#6C5CE7', '#A29BFE', '#FD79A8', '#FDCB6E', '#00B894'],
            ['#E74C3C', '#3498DB', '#2ECC71', '#F39C12', '#9B59B6'],
            ['#FF6348', '#1E90FF', '#2ED573', '#FFA502', '#7D5BA6']
        ]

        return random.choice(palettes)

    def _select_typography(self, brand_assets: Dict[str, Any]) -> List[str]:
        """Select appropriate typography"""
        if brand_assets.get('fonts'):
            return brand_assets['fonts'][:3]

        # Default font recommendations
        font_combinations = [
            ['Montserrat', 'Open Sans'],
            ['Playfair Display', 'Roboto'],
            ['Poppins', 'Lato'],
            ['Raleway', 'Source Sans Pro']
        ]

        return random.choice(font_combinations)

    def _create_layout(self, content: Dict[str, Any], specs: Dict[str, Any]) -> Dict[str, Any]:
        """Create layout composition"""
        return {
            "layout_type": "modern_clean",
            "elements": [
                {
                    "type": "text",
                    "content": content.get('text', '')[:100],
                    "position": "top",
                    "size": "large"
                },
                {
                    "type": "image",
                    "position": "center",
                    "size": "60%"
                },
                {
                    "type": "logo",
                    "position": "bottom_right",
                    "size": "small"
                },
                {
                    "type": "disclosure",
                    "content": "#ad",
                    "position": "top_left",
                    "size": "medium"
                }
            ],
            "grid": "12-column",
            "spacing": "comfortable",
            "alignment": "center"
        }

    def _generate_alt_text(self, content: Dict[str, Any]) -> str:
        """Generate accessible alt text for images"""
        text = content.get('text', '') or content.get('primary', '')

        # Extract first meaningful sentence
        sentences = text.split('.')
        if sentences:
            alt = sentences[0].strip()[:100]
            return f"Social media post: {alt}..."

        return "Social media marketing post with branded content"

    async def assess_accessibility(self, design_specs: Dict[str, Any]) -> Dict[str, Any]:
        """Assess design accessibility compliance"""
        color_palette = design_specs.get('color_palette', [])

        # Simulate contrast ratio calculation (in production, use actual color analysis)
        contrast_ratio = round(random.uniform(4.5, 7.5), 1)

        return {
            "wcag_compliant": contrast_ratio >= 4.5,
            "contrast_ratio": contrast_ratio,
            "color_blind_safe": True,
            "recommendations": [
                "Maintain minimum 4.5:1 contrast ratio",
                "Provide alt text for all images",
                "Ensure text is readable at small sizes"
            ] if contrast_ratio < 4.5 else []
        }

    async def create_brand_template(self, brand_assets: Dict[str, Any]) -> Dict[str, Any]:
        """Create reusable brand template"""
        template_id = f"template_{random.randint(1000, 9999)}"

        return {
            "template_id": template_id,
            "template_url": f"https://storage.example.com/templates/{template_id}",
            "specifications": {
                "colors": self._generate_color_palette(brand_assets),
                "fonts": self._select_typography(brand_assets),
                "logo_placement": "bottom_right",
                "disclosure_style": "top_left_label"
            },
            "variants": [
                "post_square",
                "post_portrait",
                "story",
                "reel"
            ],
            "editable_elements": [
                "headline_text",
                "body_text",
                "image_placeholder",
                "cta_button"
            ]
        }
