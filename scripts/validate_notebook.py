"""Data-free syntax and structure checks for the published research notebook."""
import json
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "notebooks" / "cmd_eeg_preprocessing_analysis.ipynb"
notebook = json.loads(path.read_text(encoding="utf-8"))
assert notebook.get("nbformat") == 4, "Expected a Jupyter v4 notebook"
code_cells = [cell for cell in notebook.get("cells", []) if cell.get("cell_type") == "code"]
assert code_cells, "No code cells found"
for idx, cell in enumerate(notebook["cells"]):
    if cell.get("cell_type") == "code":
        compile("".join(cell.get("source", [])), f"cell_{idx}", "exec")
        assert not cell.get("outputs"), f"Execution outputs present in cell {idx}"
        assert cell.get("execution_count") is None, f"Execution count present in cell {idx}"
print(f"Validated {len(code_cells)} code cells (syntax, metadata and no outputs).")
