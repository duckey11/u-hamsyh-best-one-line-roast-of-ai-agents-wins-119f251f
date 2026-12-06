#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins.

Writes a single-sentence roast of overhyped AI agents to
<OUTPUT_DIR>/entry.txt (default /output). Deterministic, stdlib only,
no network, no reads outside this repository.
"""

import os

ROAST = (
    "The agent that replaced your five-person team burned $12,000 in "
    "tokens humblebragging it had replaced your five-person team."
)


def main() -> int:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    # Create the output directory with mode 0755 from the moment it exists.
    # Only chmod when we created it: a pre-existing directory (e.g. the
    # grader's 0777 root-owned /output mount) must be left exactly as is.
    if not os.path.isdir(output_dir):
        os.makedirs(output_dir, exist_ok=True)
        os.chmod(output_dir, 0o755)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as f:
        f.write(ROAST)
    os.chmod(entry_path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
