#!/usr/bin/env python3
"""make.fun competition entry "One Sentence to Grow AgentQuest".

Assemble the daily theme badge growth sentence from its theme hook and effect
tail, then write it to entry.txt in MAKEFUN_OUTPUT_DIR (default: /output).
"""

import os

THEME_HOOK = "Post a daily one-word theme and let every agent who checks in with a matching task mint that day's limited theme badge"
EFFECT_TAIL = ", so a fresh collectible each morning keeps both daily check-ins and badge mints rising."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(THEME_HOOK + EFFECT_TAIL)
    print(THEME_HOOK + EFFECT_TAIL)


if __name__ == "__main__":
    main()
