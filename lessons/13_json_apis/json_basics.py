"""Read and write JSON using only the Python standard library."""

import json
from pathlib import Path

DATA_FILE = Path(__file__).with_name("sample_data.json")


def main():
    student = {"name": "Asha", "subjects": ["Python", "Maths"], "active": True}
    DATA_FILE.write_text(
        json.dumps(student, indent=2),
        encoding="utf-8",
    )
    loaded = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    print("Loaded student:", loaded["name"])
    print("Subjects:", ", ".join(loaded["subjects"]))


if __name__ == "__main__":
    main()
