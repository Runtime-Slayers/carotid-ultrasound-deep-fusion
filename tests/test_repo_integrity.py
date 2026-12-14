import ast
import glob
import json
import os


def test_notebooks_and_pdfs():
    notebooks = sorted(glob.glob("*.ipynb"))
    assert notebooks, "No .ipynb notebooks found at repository root."

    for nb_path in notebooks:
        with open(nb_path, "r", encoding="utf-8") as f:
            nb = json.load(f)
        assert "cells" in nb and len(nb["cells"]) > 0, f"{nb_path}: empty notebook"

        for idx, cell in enumerate(nb["cells"]):
            if cell.get("cell_type") == "code":
                src = "".join(cell["source"]) if isinstance(cell["source"], list) else cell["source"]
                ast.parse(src, filename=f"{nb_path}#cell{idx}")
                # Guard against reinstated random-label fallback or X-ray misnomer
                assert "np.random.randint(0, 5" not in src, f"{nb_path}: random 5-class label fallback found!"
                assert "X-Ray" not in src and "X-ray" not in src, f"{nb_path}: 'X-Ray' terminology found (use ultrasound)!"

    pdfs = sorted(glob.glob("docs/Stage_*.pdf"))
    assert len(pdfs) >= 4, f"Expected >= 4 stage-wise PDFs in docs/, found {len(pdfs)}"
    for pdf in pdfs:
        assert os.path.getsize(pdf) > 2000, f"PDF {pdf} appears unexpectedly small/empty."

    for req_file in ("README.md", "LICENSE", "requirements.txt", "SECURITY.md"):
        assert os.path.exists(req_file), f"Missing required file: {req_file}"

    print(f"Verified {len(notebooks)} notebooks, {len(pdfs)} stage PDFs, and all repo hygiene files.")


if __name__ == "__main__":
    test_notebooks_and_pdfs()
