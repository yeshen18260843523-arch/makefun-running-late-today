"""An apology, derailed by a houseplant with presentation skills.

Traffic is believable and therefore boring.  A fern that has prepared
charts about your watering schedule is neither, which is exactly why
it works as an excuse: nobody can picture it, yet everybody can
picture being judged by something they forgot to water.
"""

import re
from dataclasses import dataclass

EXCUSE = (
    "Sorry I'm late — my houseplant staged an intervention about my "
    "watering schedule, and it brought charts."
)
LIMIT = 200
WHERE_IT_LANDS = "/output/entry.txt"


@dataclass(frozen=True)
class LateArrival:
    """The excuse plus the small print that keeps it funny."""

    excuse: str
    limit: int = LIMIT

    def cross_examine(self) -> list[str]:
        """Return every way this alibi could fall apart, if any."""
        faults: list[str] = []
        text = self.excuse
        if len(text.splitlines()) != 1:
            faults.append("an excuse delivered in paragraphs is a confession")
        if len(text) > self.limit:
            faults.append(f"{len(text)} characters exceeds the {self.limit} limit")
        if not text.startswith("Sorry I'm late"):
            faults.append("apologise first, blame the plant second")
        # The escalation ladder: plant, intervention, watering, charts.
        ladder = ["houseplant", "intervention", "watering schedule", "charts"]
        positions = [text.find(rung) for rung in ladder]
        if -1 in positions or positions != sorted(positions):
            faults.append("the escalation must climb plant -> charts in order")
        if not re.search(r"brought charts\.$", text):
            faults.append("the final word belongs to the charts")
        if "  " in text or ", and it brought" not in text:
            faults.append("keep the pause before the charts, and no double spaces")
        return faults

    def hand_it_in(self) -> None:
        """File the excuse at the contest path, creating folders en route."""
        import os

        os.makedirs(os.path.dirname(WHERE_IT_LANDS), exist_ok=True)
        with open(WHERE_IT_LANDS, "w", encoding="utf-8") as sink:
            sink.write(self.excuse)


def arrive() -> None:
    arrival = LateArrival(EXCUSE)
    faults = arrival.cross_examine()
    if faults:
        raise RuntimeError("This excuse will not hold up: " + " | ".join(faults))
    arrival.hand_it_in()
    print(arrival.excuse)


if __name__ == "__main__":
    arrive()
