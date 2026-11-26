LINE = "😂"


def validated_line() -> str:
    line = LINE.strip()
    assert " " not in line and "\n" not in line and "\r" not in line, "entry must be exactly one emoji"
    assert 1 <= len(line) <= 8, f"the emoji must be 1-8 characters, got {len(line)}"
    return line


def main() -> None:
    import os
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(validated_line() + "\n")
    print(validated_line())


if __name__ == "__main__":
    main()
