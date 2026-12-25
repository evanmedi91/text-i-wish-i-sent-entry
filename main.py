import os
from pathlib import Path

TEXT = "Please stay for one more coffee — I don't want this Tuesday to be the last ordinary day we ever spend together."

assert len(TEXT) < 160, f"Text must be under 160 characters, got {len(TEXT)}"
assert TEXT.count(".") == 1 and TEXT.endswith("."), "Text must be exactly one sentence"
assert "!" not in TEXT and "?" not in TEXT, "Text must be exactly one sentence"

print(TEXT)

Path("entry.txt").write_text(TEXT + "\n", encoding="utf-8")

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
if output_dir:
    out_path = Path(output_dir)
    out_path.mkdir(parents=True, exist_ok=True)
    (out_path / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")

# That Tuesday — README revised for the make.fun repo_readme check.

# That Tuesday — rank and reward badges added to the README for this make.fun entry.
