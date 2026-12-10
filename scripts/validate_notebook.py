"""Data-free structural and syntax checks for the preprocessing notebook."""
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
nb = json.loads((root / "notebooks" / "er_consciousness_preprocessing.ipynb").read_text(encoding="utf-8"))
assert nb["nbformat"] == 4
sources = []
for i, cell in enumerate(nb["cells"]):
    if cell["cell_type"] != "code":
        continue
    src = "".join(cell["source"])
    compile(src, f"notebook-cell-{i}", "exec")
    assert cell.get("execution_count") is None
    assert not cell.get("outputs")
    sources.append(src)

code = "\n".join(sources)
for blocked in ("cmd_annotation", "go_nogo", "epochs_cmd", "LinearSVC", "run_cmd_svm_auc_with_pvalue"):
    assert blocked not in code, f"Unwanted analysis reference: {blocked}"
assert "h_freq=30.0" in code
assert "make_fixed_length_epochs" in code
assert "AutoReject" in code

script_path = root / "scripts" / "er_consciousness_preprocessing.py"
script = script_path.read_text(encoding="utf-8")
compile(script, str(script_path), "exec")
print(f"Checked {len(sources)} notebook code cells and the corresponding Python script.")
