# The 2 AM Fridge Excuse: the fridge confesses in one line.
# Vacation Mode is a real smart-fridge setting, meant for holidays.
# Here the fridge switched it on by itself in the middle of the night,
# so the snacks "checked out" for good: no luggage, no forwarding
# address, and nobody left to blame but the appliance.
from os import chmod, makedirs
from os.path import dirname

EXCUSE = (
    "At 2 AM I set Vacation Mode; "
    "snacks left without luggage or forwarding address."
)
DESTINATION = "/output/entry.txt"


def render_excuse():
    """Return the single excuse line, newline terminated."""
    words = EXCUSE.split()
    assert 1 <= len(words) <= 100, len(words)
    assert len(EXCUSE) == 79, len(EXCUSE)
    return EXCUSE + "\n"


def write_entry(target=DESTINATION):
    """Write the excuse straight to its destination, world-readable."""
    folder = dirname(target)
    if folder:
        makedirs(folder, exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(render_excuse())
    chmod(target, 0o644)
    return target


if __name__ == "__main__":
    write_entry()
