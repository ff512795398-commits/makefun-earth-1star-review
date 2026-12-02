"""One-Star Reviews of Planet Earth — make.fun entry.

Writes exactly one line — a funny one-star review of Planet Earth —
to /output/entry.txt.
"""

import os
import stat

ENTRY = "One star. Great views, terrible Wi-Fi, the locals keep asking me to 'touch grass' while standing on it. Would not orbit again."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
