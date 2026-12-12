import os
from pathlib import Path

POPUP_OPENING = "Restart required to install updates"
UPDATE_PAYOFF = "(we moved one settings button)"
WORST_MOMENT = "yes, now, mid-deadline, 40 unsaved tabs open"
RESTART_BUTTON = "[Restart now]"
SNOOZE_BUTTON = "[Snooze, and I'll ambush your client call in 10]"
OUTPUT_PATH = Path("/output/entry.txt")


def build_popup_line():
    first_half = f"{POPUP_OPENING} {UPDATE_PAYOFF}: {WORST_MOMENT}."
    second_half = f"{RESTART_BUTTON} {SNOOZE_BUTTON}"
    return f"{first_half} {second_half}"


def write_entry():
    line = build_popup_line().strip()
    if "\n" in line or "\r" in line:
        raise ValueError("popup must stay on one line")
    if not 1 <= len(line) <= 199:
        raise ValueError("popup line length out of range")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="utf-8")
    os.chmod(OUTPUT_PATH, 0o644)
    return line


if __name__ == "__main__":
    write_entry()
