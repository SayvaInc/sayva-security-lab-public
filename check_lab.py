"""Check that every line number in flaws.csv is right. Reads files only; runs no lab code.

python3 check_lab.py         check
python3 check_lab.py --fix   fill in the line numbers
"""
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def find_line(row):
    path = ROOT / row["file"]
    if not path.exists():
        return None
    lines = path.read_text("utf8").splitlines()
    if row["type"] == "dependency":
        name, version = row["flaw"].rsplit(" ", 1)
        wanted = (f"{name}=={version}", f'"{name}": "{version}"')
        hits = [n for n, text in enumerate(lines, 1) if text.strip().rstrip(",") in wanted]
    elif path.suffix == ".pem":
        hits = [n for n, text in enumerate(lines, 1) if text.startswith("-----BEGIN")]
    elif row["type"] == "secret":  # the marker is on the line above the value
        hits = [n + 1 for n, text in enumerate(lines, 1) if text.split()[1:] == [row["id"]]]
    else:
        hits = [n for n, text in enumerate(lines, 1) if text.endswith(" " + row["id"])]
    return hits[0] if len(hits) == 1 else None


with open(ROOT / "flaws.csv", newline="", encoding="utf8") as handle:
    rows = list(csv.DictReader(handle))
bad = 0
for row in rows:
    line = find_line(row)
    if "--fix" in sys.argv and line:
        row["line"] = str(line)
    if line is None or row["line"] != str(line):
        bad += 1
        print("FAIL", row["id"], row["file"], "listed:", row["line"] or "none", "found:", line)
if "--fix" in sys.argv:
    with open(ROOT / "flaws.csv", "w", newline="", encoding="utf8") as handle:
        writer = csv.DictWriter(handle, rows[0].keys(), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
print(f"{len(rows) - bad} of {len(rows)} entries match")
sys.exit(bool(bad))
