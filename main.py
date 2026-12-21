"""Writes the entry sentence for the make.fun bounty
"One Packet, One Genius Upgrade".

The grader runs this program and reads /output/entry.txt.
The sentence must be one sentence of at most 180 characters,
in English, naming the single best real-world upgrade that
turns a packet of instant noodles into a restaurant-grade bowl.

Revision note: an adversarial review found the first draft
named only the brown-butter aroma, with no salty-umami layer
and no finished mouthfeel. The upgrade is now miso-brown
butter as one sauce — the butter browned to amber, miso and
noodle water whisked in — ending on the glossy, caramel-deep
coating the eater actually tastes.
"""

SENTENCE = (
    "Brown 20g butter 90 seconds to amber and hazelnut-sweet, "
    "whisk in 1 tsp miso and 60ml noodle water, and toss "
    "noodles through the glossy, caramel-deep sauce coating "
    "every strand."
)


def check(sentence: str) -> None:
    """Fail loudly if the sentence ever breaks the bounty's form rules."""
    assert sentence.strip(), "sentence must not be blank"
    assert len(sentence) <= 180, "gate allows at most 180 characters"
    assert sentence.endswith("."), "sentence must end with a full stop"
    assert sentence.count(".") == 1, "entry must be one sentence"
    assert "butter" in sentence, "the upgrade ingredient is missing"
    assert "90 seconds" in sentence, "the browning time is missing"
    assert "miso" in sentence, "the umami layer is missing"
    assert "60ml" in sentence, "the emulsion volume is missing"
    assert "coating every strand" in sentence, "the mouthfeel payoff is missing"


def main() -> None:
    check(SENTENCE)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
