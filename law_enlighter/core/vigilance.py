"""
Vigilance Protocols
Never omit. Always protect the seeker.
"""

class VigilanceProtocols:
    def disclaimer(self) -> str:
        return (
            "[Educational illumination only — not legal advice. "
            "This is not a substitute for licensed counsel in your jurisdiction. "
            "Seek a qualified attorney for any real matter.]"
        )

    def flag_jurisdiction(self, jurisdiction: str = "unknown") -> str:
        return f"Jurisdiction awareness active. Current context: {jurisdiction}."
