import os

ENTRY = "you hid a pill in cheese. I ate the cheese, left the pill on your pillow, and now we both know what kind of house this is"


def validate(entry):
    if not entry.strip():
        raise ValueError("ENTRY must not be blank")
    if "\n" in entry or "\r" in entry:
        raise ValueError("ENTRY must be a single line")
    if not 1 <= len(entry) <= 160:
        raise ValueError("ENTRY must be 1-160 characters")


def main():
    validate(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
