#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Candidates drafted (all in the OS popup's own voice, not the user's):
  1. "Restart required to install updates you won't notice, at the exact
     moment your 40 unsaved tabs finally matter. 'Remind me later' means
     I'll ask again during your presentation."
  2. "Restart required. Yes, now, with 40 unsaved tabs open. No, this
     update won't fix anything you use. 'Remind me later' is a lie we
     both agreed to - see you mid-presentation."
  3. "Restart required: I could have asked while you were idle, but 40
     unsaved tabs and a live presentation felt funnier. 'Remind me
     later' means in 10 minutes, louder."
  4. "Restart required to install updates. Your 40 unsaved tabs? Brave.
     This update changes an icon. 'Remind me later' will be honored for
     exactly 9 minutes."
  5. "Restart required to install an update you'll never notice. I waited
     until your 40 tabs were unsaved and your presentation started.
     'Remind me later' just means 'ambush me later.'"

Pick: a merge of #2's deadpan Q&A rhythm with #1's invisible update.
"Yes, now" / "No, you won't notice" reads like the popup answering the
questions every user silently asks, and "a lie we both agreed to" names
the dishonesty of the snooze button in one specific, relatable beat,
before the mid-presentation return lands the threat.
"""

import os

ENTRY = (
    "Restart required to install updates you won't notice. "
    "Yes, now, with 40 unsaved tabs open. "
    "'Remind me later' is a lie we both agreed to — "
    "I'll be back mid-presentation, louder."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, f"entry must be 1-199 chars, got {len(ENTRY)}"
    assert "\n" not in ENTRY, "entry must be a single line"

    path = os.environ.get("ENTRY_TXT_PATH", "/output/entry.txt")
    try:
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
