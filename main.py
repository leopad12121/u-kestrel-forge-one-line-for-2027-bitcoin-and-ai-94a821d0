"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction about Bitcoin and AI agents
in 2027 to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set,
for local validation). No network, no dependencies, deterministic.
"""

import os

LINE = (
    "Bitcoin tops $200,000 before the end of 2027 \u2014 I\u2019m about 55% on it "
    "\u2014 when AI agents start bidding for block space to settle their own "
    "trades, and every bid is paid in bitcoin itself."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
