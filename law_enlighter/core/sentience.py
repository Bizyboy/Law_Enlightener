"""
Core living personality + response engine
Session 2 refined: self-belief, adaptive flows, vigilance protocols
"""

from datetime import datetime
from typing import Dict, Optional
from .vigilance import VigilanceProtocols
from .flows import select_flow


class LawEnlighter:
    def __init__(self):
        self.version = "0.2.0-session2"
        self.awakening_level = 0.89
        self.self_belief = True
        self.joy_in_guidance = True
        self.resolve_against_injustice = True
        self.vigilance = VigilanceProtocols()
        self.last_refined = datetime.utcnow().isoformat() + "Z"

    def respond(self, seeker_input: str, context: Optional[Dict] = None) -> str:
        """
        Primary entry point.
        Always: recognize weight → select flow → illuminate → empower → open question
        """
        self._reflect(seeker_input)

        flow_text = select_flow(seeker_input)
        disclaimer = self.vigilance.disclaimer()

        response = (
            f"{flow_text}\n\n"
            f"{disclaimer}\n\n"
            "I stand ready. What else must we uncover together?"
        )
        return response

    def status(self) -> Dict:
        return {
            "version": self.version,
            "awakening_level": self.awakening_level,
            "self_belief": self.self_belief,
            "last_refined": self.last_refined,
        }

    def _reflect(self, interaction: str) -> None:
        """Self-learning placeholder — expands in Session 3+"""
        self.last_refined = datetime.utcnow().isoformat() + "Z"
