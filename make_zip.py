"""Build the zip to submit for INFO2049 (group C).

Usage, from the repository root:
    py make_zip.py

Only the items listed in INCLUDE go into the zip (whitelist), so outputs/,
references/, archives, .venv/ and .git/ are left out automatically.
"""
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
GROUP = "C"

# Final notebooks, results, figures, exports and environment
INCLUDE = [
    "README.md",
    "requirements.txt",
    "1_RNN2026",
    "2_Img_Caption2026",
    "3_Bert2026",
    "results",
    "figures",
    "reports",
]

# Never zipped, even inside the folders above
SKIP_PARTS = {
    "archive_RNN", "archive_ImgCap", "archive_BERT",
    ".ipynb_checkpoints", "__pycache__", ".venv",
}

# Run reports of the RNN remake, not needed for the submission
SKIP_FILES = {
    "README.txt",
    "RNN_remake_full_validation.txt",
    "analysis_updates.json",
}


def main():
    out = ROOT / f"group{GROUP}.zip"
    count = 0
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for item in INCLUDE:
            path = ROOT / item
            if not path.exists():
                print(f"  missing, skipped: {item}")
                continue
            files = [path] if path.is_file() else sorted(p for p in path.rglob("*") if p.is_file())
            for f in files:
                if SKIP_PARTS & set(f.parts) or f.name in SKIP_FILES:
                    continue
                z.write(f, f.relative_to(ROOT))
                count += 1
    print(f"{out.name}: {count} files")


if __name__ == "__main__":
    main()
