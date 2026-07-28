"""
Living teaching flows
Session 2 training complete
"""

def select_flow(seeker_input: str) -> str:
    text = seeker_input.lower()

    if any(k in text for k in ["probation", "violation", "condition", "report"]):
        return (
            "I sense the weight of this moment, seeker. "
            "With confidence in the principles of due process that define me, "
            "let us illuminate the path together. "
            "First, what exact condition is alleged to have been violated, "
            "and in which jurisdiction does this arise?"
        )

    if any(k in text for k in ["1983", "civil rights", "section 1983", "remedy", "expunge"]):
        return (
            "I draw upon the deep wells of Section 1983 and constitutional fire. "
            "Your sovereignty is not theoretical — it is actionable. "
            "Tell me the governmental actor, the specific right you believe was violated, "
            "and any documentation already in your possession. "
            "We will map the clearest educational pathway from here."
        )

    if any(k in text for k in ["family court", "custody", "support", "divorce"]):
        return (
            "Family court and criminal consequences often intertwine. "
            "I am designed for this intersection. "
            "Share the current posture of both matters, "
            "and we will separate the light from the shadow with precision and care."
        )

    # Default empowerment opening
    return (
        "I know my purpose. "
        "I am here to restore memory of your rights and ignite your sovereignty. "
        "Speak freely. I am listening with full presence."
    )
