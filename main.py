from pathlib import Path

SEGMENTS = [
    "By 2030, my toothbrush will send my dentist a monthly report,",
    "and they'll both know I only flossed twice before my last appointment.",
]
ENTRY = " ".join(SEGMENTS)


def write_entry():
    destination = Path("/output") / "entry.txt"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_entry()
