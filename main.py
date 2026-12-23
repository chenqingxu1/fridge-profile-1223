#!/usr/bin/env python3
# fridge-profile-1223: a one-line dating profile, authored by the fridge.
# Judges read the printed line plus entry.txt / dossier.json in the output dir.
import json
import os
import pathlib

PROFILE_LINE = "Tall, cold, emotionally available at 3 a.m. I hold leftovers and secrets equally well. Swipe right for cheese."
BOUNTY_TITLE = "Your Fridge Writes Your Dating Profile"


def collect_targets():
    targets = [pathlib.Path(__file__).resolve().parent / "output"]
    configured = os.getenv("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        base = pathlib.Path(configured)
        targets.insert(0, base / "output")
        targets.insert(0, base)
    return targets


def persist(folder):
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(PROFILE_LINE + "\n", encoding="utf-8")
    payload = {"entry": PROFILE_LINE, "title": BOUNTY_TITLE}
    (folder / "dossier.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    for destination in collect_targets():
        try:
            persist(destination)
        except OSError:
            pass
    print(PROFILE_LINE)
