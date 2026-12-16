import os

ENTRY = "By 2030, my toothbrush will send my dentist a monthly report, and they'll both know I only flossed twice before my last appointment."


def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    write_entry()
