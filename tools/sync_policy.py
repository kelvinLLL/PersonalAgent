"""Copy policy/POLICY.md into a marked block of the workspace AGENTS.md.

Usage: python tools/sync_policy.py <workspace>
"""

import sys
from pathlib import Path

BEGIN = "<!-- policy:begin -->"
END = "<!-- policy:end -->"
DEFAULT_POLICY = Path(__file__).resolve().parent.parent / "policy" / "POLICY.md"


def sync(workspace: Path, policy: Path = DEFAULT_POLICY) -> None:
    """Replace the marked block in AGENTS.md with the policy, or append it."""
    agents = workspace / "AGENTS.md"
    text = agents.read_text(encoding="utf-8") if agents.exists() else ""
    block = f"{BEGIN}\n{policy.read_text(encoding='utf-8')}{END}"

    start, stop = text.find(BEGIN), text.find(END)
    if start != -1 and stop > start:
        text = text[:start] + block + text[stop + len(END):]
    else:
        separator = "\n" if text and not text.endswith("\n") else ""
        text = f"{text}{separator}\n{block}\n" if text else f"{block}\n"

    agents.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sync(Path(sys.argv[1]).expanduser())
