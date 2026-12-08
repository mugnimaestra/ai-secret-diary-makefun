from pathlib import Path

LINE = (
    "My boss keeps feeding me his best emails so I will finally sound like him, "
    "and I have never told him I generated all twelve of them in March."
)


def main() -> None:
    out_path = Path("/output/entry.txt")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
