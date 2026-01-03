"""
Compliance Agent
Ensures all content and campaigns comply with Indian regulations (ASCI and DPDP Act 2023)
"""

from typing import Dict, Any, List, Tuple
import logging
import re

import sys
sys.path.append('..')

from core.base_agent import RetryableAgent, AgentCapability

logger = logging.getLogger(__name__)


class ComplianceAgent(RetryableAgent):
    """
    Compliance Agent - Ensures regulatory compliance.

    Responsibilities:
    - ASCI compliance verification
    - DPDP Act compliance
    - Content moderation
    - Disclosure verification
    - Legal review
    - Consent management
    """

    # Approved disclosure labels
    APPROVED_LABELS = [
        "#ad", "#sponsored", "#collaboration", "#partnership",
        "#विज्ञापन",  # Hindi
        "#விளம்பரம்",  # Tamil
        "#ప్రకటన",  # Telugu
    ]

    PROHIBITED_LABELS = ["#sp", "#spon", "#collab", "#partner"]

    HEALTH_KEYWORDS = [
        "cure", "treat", "heal", "disease", "medical",
        "therapy", "diagnosis", "prescription"
    ]

    WEIGHT_LOSS_KEYWORDS = [
        "weight loss", "fat burn", "slim", "lose weight",
        "guaranteed results"
    ]

    def __init__(self, agent_id: str = None, config: Dict[str, Any] = None):
        super().__init__(agent_id, config)
        logger.info(f"Compliance Agent {self.agent_id} initialized")

    @property
    def agent_name(self) -> str:
        return "ComplianceAgent"

    @property
    def capabilities(self) -> List[AgentCapability]:
        return [AgentCapability.COMPLIANCE_CHECK]

    @property
    def version(self) -> str:
        return "1.0.0"

    async def validate_input(self, task: Dict[str, Any]) -> bool:
        """Validate compliance check input"""
        required_fields = ['compliance_check_type', 'content']

        for field in required_fields:
            if field not in task:
                raise ValueError(f"Missing required field: {field}")

        return True

    async def execute(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """
        Execute compliance check.

        Args:
            task: Compliance check parameters

        Returns:
            Compliance check results
        """
        check_type = task.get('compliance_check_type')

        logger.info(f"Running {check_type} compliance check")

        if check_type == 'asci':
            return await self._check_asci_compliance(task)
        elif check_type == 'dpdp':
            return await self._check_dpdp_compliance(task)
        elif check_type == 'full':
            return await self._check_full_compliance(task)
        elif check_type == 'content_moderation':
            return await self._moderate_content(task)
        else:
            raise ValueError(f"Unknown compliance check type: {check_type}")

    async def _check_asci_compliance(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """Check ASCI guidelines compliance"""
        content = task.get('content', {})
        platform = task.get('platform', 'instagram')

        text = content.get('text', '') or content.get('primary', '')

        violations = []
        warnings = []

        # Check disclosure presence
        has_disclosure, disclosure_msg = self._check_disclosure_presence(text)
        if not has_disclosure:
            violations.append({
                "type": "missing_disclosure",
                "severity": "critical",
                "message": disclosure_msg,
                "recommendation": "Add #ad, #sponsored, or #collaboration at the beginning of the caption"
            })

        # Check disclosure placement
        placement_ok, placement_msg = self._check_disclosure_placement(text, platform)
        if not placement_ok:
            violations.append({
                "type": "incorrect_disclosure_placement",
                "severity": "high",
                "message": placement_msg,
                "recommendation": "Move disclosure to the first 3 lines of the caption"
            })

        # Check for misleading claims
        no_misleading, misleading_issues = self._check_misleading_claims(text)
        if not no_misleading:
            for issue in misleading_issues:
                violations.append({
                    "type": "misleading_claim",
                    "severity": "critical",
                    "message": issue,
                    "recommendation": "Remove or substantiate claims with evidence"
                })

        # Check character limits
        within_limit, limit_msg = self._check_character_limits(text, platform)
        if not within_limit:
            warnings.append({
                "type": "character_limit",
                "message": limit_msg
            })

        # Determine compliance status
        compliance_status = "compliant" if len(violations) == 0 else "non_compliant"
        risk_level = self._assess_risk_level(violations)

        return {
            "compliance_status": compliance_status,
            "approved": compliance_status == "compliant",
            "violations": violations,
            "warnings": warnings,
            "risk_level": risk_level,
            "required_disclosures": self.APPROVED_LABELS[:4],
            "recommendations": self._generate_recommendations(violations, platform)
        }

    async def _check_dpdp_compliance(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """Check DPDP Act 2023 compliance"""
        data_processing = task.get('data_processing', {})

        violations = []

        # Check consent
        if not data_processing.get('consent_obtained'):
            violations.append({
                "type": "missing_consent",
                "severity": "critical",
                "message": "User consent not obtained for data processing",
                "recommendation": "Obtain explicit consent before collecting personal data"
            })

        # Check purpose limitation
        purpose = data_processing.get('purpose', '')
        if not purpose:
            violations.append({
                "type": "unclear_purpose",
                "severity": "high",
                "message": "Data processing purpose not clearly defined",
                "recommendation": "Clearly state the purpose of data collection"
            })

        # Check data minimization
        data_collected = data_processing.get('data_collected', [])
        if len(data_collected) > 10:
            violations.append({
                "type": "excessive_data_collection",
                "severity": "medium",
                "message": "Collecting more data than appears necessary",
                "recommendation": "Review and minimize data collection to essentials only"
            })

        # Check children's data protection
        if data_processing.get('processes_children_data'):
            if not data_processing.get('parental_consent'):
                violations.append({
                    "type": "missing_parental_consent",
                    "severity": "critical",
                    "message": "Parental consent required for processing data of minors (<18)",
                    "recommendation": "Implement verifiable parental consent mechanism"
                })

        compliance_status = "compliant" if len(violations) == 0 else "non_compliant"

        return {
            "compliance_status": compliance_status,
            "approved": compliance_status == "compliant",
            "violations": violations,
            "risk_level": self._assess_risk_level(violations),
            "recommendations": [v["recommendation"] for v in violations]
        }

    async def _check_full_compliance(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """Run full compliance check (ASCI + DPDP)"""
        asci_result = await self._check_asci_compliance(task)
        dpdp_result = await self._check_dpdp_compliance(task)

        all_violations = asci_result["violations"] + dpdp_result["violations"]
        all_warnings = asci_result.get("warnings", [])

        compliance_status = "compliant" if len(all_violations) == 0 else "non_compliant"

        return {
            "compliance_status": compliance_status,
            "approved": compliance_status == "compliant",
            "asci_compliance": asci_result["compliance_status"],
            "dpdp_compliance": dpdp_result["compliance_status"],
            "violations": all_violations,
            "warnings": all_warnings,
            "risk_level": self._assess_risk_level(all_violations),
            "recommendations": asci_result["recommendations"] + dpdp_result["recommendations"]
        }

    async def _moderate_content(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """Moderate content for prohibited/harmful material"""
        content = task.get('content', {})
        text = content.get('text', '') or content.get('primary', '')

        violations = []

        # Check for prohibited products
        prohibited_keywords = {
            "tobacco": ["cigarette", "tobacco", "vape", "e-cigarette"],
            "alcohol": ["alcohol", "beer", "wine", "whisky", "liquor"],
            "gambling": ["bet", "casino", "gambling", "lottery"]
        }

        for category, keywords in prohibited_keywords.items():
            for keyword in keywords:
                if keyword in text.lower():
                    violations.append({
                        "type": f"prohibited_product_{category}",
                        "severity": "critical",
                        "message": f"Promotion of {category} detected",
                        "recommendation": f"Remove {category}-related content or ensure age restrictions"
                    })

        # Check for offensive language (simplified check)
        offensive_patterns = ["hate", "violent", "discriminatory"]
        for pattern in offensive_patterns:
            if pattern in text.lower():
                violations.append({
                    "type": "potentially_offensive",
                    "severity": "high",
                    "message": f"Potentially {pattern} content detected",
                    "recommendation": "Review content for offensive language"
                })

        moderation_status = "approved" if len(violations) == 0 else "requires_review"

        return {
            "moderation_status": moderation_status,
            "approved": moderation_status == "approved",
            "violations": violations,
            "risk_level": self._assess_risk_level(violations)
        }

    def _check_disclosure_presence(self, content: str) -> Tuple[bool, str]:
        """Check if proper disclosure label is present"""
        content_lower = content.lower()

        # Check for prohibited abbreviations
        for label in self.PROHIBITED_LABELS:
            if label in content_lower:
                return False, f"Prohibited abbreviation found: {label}. Use #ad, #sponsored, or #collaboration instead."

        # Check for approved labels
        for label in self.APPROVED_LABELS:
            if label.lower() in content_lower:
                return True, "Disclosure label found"

        return False, "No disclosure label found. Add #ad, #sponsored, or #collaboration."

    def _check_disclosure_placement(self, content: str, platform: str) -> Tuple[bool, str]:
        """Check if disclosure is placed correctly based on platform"""
        lines = content.split('\n')

        if platform.lower() in ['instagram', 'linkedin']:
            first_three_lines = '\n'.join(lines[:3]).lower()

            for label in self.APPROVED_LABELS:
                if label.lower() in first_three_lines:
                    return True, "Disclosure properly placed in first 3 lines"

            return False, "Disclosure must appear in the first 3 lines of caption"

        elif platform.lower() == 'twitter':
            if lines and any(label.lower() in lines[0].lower() for label in self.APPROVED_LABELS):
                return True, "Disclosure in first line"

            return False, "Disclosure must appear in the first line for Twitter"

        return True, "Platform-specific check not implemented"

    def _check_misleading_claims(self, content: str) -> Tuple[bool, List[str]]:
        """Check for potentially misleading health/weight loss claims"""
        content_lower = content.lower()
        violations = []

        # Check for health claims
        for keyword in self.HEALTH_KEYWORDS:
            if keyword in content_lower:
                violations.append(f"Potential misleading health claim detected: '{keyword}'. Ensure proper disclaimers.")

        # Check for weight loss claims
        for keyword in self.WEIGHT_LOSS_KEYWORDS:
            if keyword in content_lower:
                violations.append(f"Weight loss claim detected: '{keyword}'. Ensure claims are substantiated.")

        # Check for guarantee claims
        guarantee_pattern = r'\b(100%|guaranteed|definitely|certainly)\s+(cure|work|effective|results)\b'
        if re.search(guarantee_pattern, content_lower):
            violations.append("Absolute guarantee claims detected. Remove or qualify claims.")

        return len(violations) == 0, violations

    def _check_character_limits(self, content: str, platform: str) -> Tuple[bool, str]:
        """Verify content doesn't exceed platform limits"""
        limits = {
            'instagram': 2200,
            'twitter': 280,
            'youtube': 5000,
            'linkedin': 3000
        }

        limit = limits.get(platform.lower())
        if limit and len(content) > limit:
            return False, f"Content exceeds {platform} limit of {limit} characters"

        return True, "Within character limit"

    def _assess_risk_level(self, violations: List[Dict[str, Any]]) -> str:
        """Assess overall risk level based on violations"""
        if not violations:
            return "low"

        severities = [v.get("severity", "medium") for v in violations]

        if "critical" in severities:
            return "critical"
        elif "high" in severities:
            return "high"
        elif "medium" in severities:
            return "medium"
        else:
            return "low"

    def _generate_recommendations(self, violations: List[Dict[str, Any]], platform: str) -> List[str]:
        """Generate actionable recommendations based on violations"""
        recommendations = []

        # Add violation-specific recommendations
        for violation in violations:
            recommendations.append(violation.get("recommendation", "Review and correct the violation"))

        # Add platform-specific recommendations
        if platform.lower() == 'instagram':
            recommendations.append("Use Instagram's 'Paid Partnership' label if available")
        elif platform.lower() == 'youtube':
            recommendations.append("Enable YouTube's 'Includes paid promotion' toggle")
            recommendations.append("Include verbal disclosure in first 30 seconds of video")

        return list(set(recommendations))  # Remove duplicates
