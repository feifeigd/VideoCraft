"""Reproduce refresh dates without shell-dependent JSON argument quoting."""
import json
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parents[2]
run = Path(__file__).resolve().parent
kit = root / ".agents/skills/bmad-deep-recon/scripts/recon_kit.py"
result_path = run / "staleness-results.json"
with result_path.open("w", encoding="utf-8") as output:
    result = subprocess.run(
        ["uv", "run", str(kit), "--project-root", str(root), "staleness",
         str(run / "staleness-input.json"), "--windows",
         json.dumps({"pricing": 1, "compatibility": 1, "legal": 3}),
         "--today", "2026-12-06"],
        stdout=output, check=False,
    )
if result.returncode not in (0, 1):
    raise SystemExit(result.returncode)
data = json.loads(result_path.read_text(encoding="utf-8"))
expected = json.loads((run / "staleness-input.json").read_text(encoding="utf-8"))
assert len(data["claims"]) == len(expected["claims"])
assert data["stale_count"] == 2
assert data["no_window_classes"] == []
print(json.dumps({key: data[key] for key in
                 ("today", "stale_count", "earliest_recheck")}, indent=2))
print("Two publication-age alerts are reminders to recheck legal terms, not declarations of invalidity.")
