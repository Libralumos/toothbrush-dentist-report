from pathlib import Path

PARTS = [
    "By 2030, my toothbrush will send my dentist a monthly report,",
    "and they'll both know I only flossed twice before my last appointment.",
]
ENTRY = " ".join(PARTS)


def write_entry():
    output = Path("/output") / "entry.txt"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_entry()
