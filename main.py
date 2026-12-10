# SPDX-License-Identifier: MIT
"""Homemade Sauvage recipe; writes the text to /output/entry.txt."""
from pathlib import Path

TEXT = (
    "Homemade Sauvage, original formula, 20 ml jar. "
    "Safety first: patch test one drop on inner elbow, wait 24 hours, alcohol is flammable so keep it away from flame, mix ventilated with windows open, store the bottle sealed cool and dark after. "
    "Base first, ambroxan 0.55 ml and vanilla absolute 0.20 ml in perfumers alcohol 17.60 ml, swirl till clear, rest 24 hours. "
    "Top next, Calabrian bergamot 0.90 ml. "
    "Heart after, Sichuan pepper 0.35 ml, lavender 0.30 ml, star anise 0.10 ml. "
    "Seal and macerate 14 days dark, shake daily. "
    "Total scent 2.40 ml in 20.00 ml, so 12.0% eau de parfum. "
    "Spray it and bergamot hits first, peppered lavender follows, ambroxan and vanilla stay on skin till midnight"
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
