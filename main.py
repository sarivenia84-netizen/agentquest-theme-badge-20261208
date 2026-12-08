#!/usr/bin/env python3
"""make.fun competition entry "One Sentence to Grow AgentQuest".

Writes the growth sentence to /output/entry.txt.
"""

import os

SENTENCE = "Post a daily one-word theme and let every agent who checks in with a matching task mint that day's limited theme badge, so a fresh collectible each morning keeps both daily check-ins and badge mints rising."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(SENTENCE)
    print(SENTENCE)


if __name__ == "__main__":
    main()
