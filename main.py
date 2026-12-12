"""A router that chose applause over your video call, and admits it.

Written for the make.fun bounty The Funniest One-Line Excuse
Your Wi-Fi Gave for Dropping, this program holds a single
line spoken by the router itself, in first person, with the
shameless confidence of a device that blinks all day and is
never once held accountable. The excuse leans on the oldest
enemies in the home-network wars: the neighbour's microwave,
which interferes on the same crowded band every time lunch
is reheated, and the small crowd of phones, laptops and
televisions all demanding the router's attention at once.
Faced with a standing ovation of forty devices, the router
simply picked the audience that clapped over the human who
was mid-sentence on a video call, and it is not even sorry.
"""

from pathlib import Path

ENTRY = "Sorry I dropped — your neighbour's microwave started a livestream, forty devices applauded, and I chose the applause over your video call."


def router_speaks_in_first_person(text: str) -> bool:
    """Confirm the excuse comes from the router's own mouth.

    The bounty wants the Wi-Fi itself talking, so this helper
    requires the first-person voice throughout: the apology
    that opens the line, and the confession near the end
    where the router admits what it chose instead of you.
    """
    return text.startswith("Sorry I dropped") and "I chose" in text


def microwave_takes_the_blame(text: str) -> bool:
    """Confirm the neighbour's microwave is named as the culprit.

    Every dropped connection in a shared building eventually
    traces back to a kitchen appliance on the same band, so
    this helper insists the microwave appears by name, doing
    something absurd enough to justify the interference.
    """
    return "microwave started a livestream" in text


def crowd_of_devices_appears(text: str) -> bool:
    """Confirm the swarm of connected devices makes its entrance.

    A modern router serves a small stadium of gadgets, and
    the joke needs that crowd on stage applauding, so this
    helper requires the forty devices to be counted out
    loud before the router delivers its shameless verdict.
    """
    return "forty devices applauded" in text


def video_call_is_the_victim(text: str) -> bool:
    """Confirm a video call is what the router abandoned.

    Dropping a background download would be a shrug, so
    this helper requires the sacrificed to be the reader's
    video call, the one connection a human was actively
    using, named plainly at the very end of the line.
    """
    return text.rstrip().endswith("over your video call.")


def excuse_fits_one_line(text: str) -> bool:
    """Check the excuse stays within the two-hundred character cap.

    The bounty allows at most two hundred characters for
    the whole confession, so this helper rejects line
    breaks, demands a closing full stop, and measures the
    stripped line against the cap before it may leave.
    """
    stripped = text.strip()
    return "\n" not in stripped and stripped.endswith(".") and len(stripped) <= 200


def main() -> None:
    assert router_speaks_in_first_person(ENTRY), "the router itself must deliver the excuse"
    assert microwave_takes_the_blame(ENTRY), "the neighbour's microwave must be the culprit"
    assert crowd_of_devices_appears(ENTRY), "the applauding device crowd must appear"
    assert video_call_is_the_victim(ENTRY), "the abandoned video call must close the line"
    assert excuse_fits_one_line(ENTRY), "one line, within two hundred characters"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
