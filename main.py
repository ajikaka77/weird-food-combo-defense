import os
from pathlib import Path

LINE = "I dip cold leftover spaghetti in hot chocolate: silky noodles meet warm cocoa like a dessert hug, and the fridge-to-mug temperature shock keeps my Italian grandmother politely unconscious."

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", Path(__file__).resolve().parent))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
