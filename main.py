#!/usr/bin/env python3
"""Write one short Yelp-style text for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = "Two stars. Third this week, 2:09am. Poured into Tuesday's mug; the ring from last night floated up and joined mine."

assert 1 <= len(TEXT) <= 280

output_dir_name = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
output_dir = Path(output_dir_name)
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")

print(len(TEXT), file=sys.stderr)
