import os

ENTRY = "Five more, please \u2014 my roommate Leo texted my boss I'm showering, so getting up makes us both liars."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # One-line guard: the entry must stay a single line, never wrap.
    assert "\n" not in ENTRY and "\r" not in ENTRY
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # Read-back guard: the judged file must hold exactly the entry.
    with open(path, encoding="utf-8") as f:
        assert f.read().strip() == ENTRY


if __name__ == "__main__":
    main()
