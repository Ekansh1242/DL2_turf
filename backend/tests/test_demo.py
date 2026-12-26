"""Keep the offline tutorial in sync with the production booking window."""
import json
from pathlib import Path


def test_demo_matches_backend_and_examples():
    root = Path(__file__).resolve().parents[2]
    notebook = json.loads((root / "demo.ipynb").read_text(encoding="utf-8"))
    cells = {cell["id"]: "".join(cell["source"]) for cell in notebook["cells"]}
    rules = root / "backend/app/domain/services/slot_window.py"
    assert cells["rules"].strip() == rules.read_text(encoding="utf-8").strip()
    namespace = {"__name__": __name__}
    for name in ("rules", "clock", "examples"):
        exec(cells[name], namespace)
    preview = namespace["preview"]
    assert preview("07:29", 8) == "Too early | Opens at 07:30"
    assert preview("07:30", 8) == "Open | Play 08:00–09:00 | 60 minutes"
    assert preview("08:15", 8) == "Open | Play 08:15–09:00 | 45 minutes"
    assert preview("09:00", 8) == "Closed | Ended at 09:00"
    assert preview("18:59", 18).endswith("| 1 minute")
