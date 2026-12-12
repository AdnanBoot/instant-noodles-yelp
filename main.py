from pathlib import Path

REVIEW = (
    "★★☆☆☆ Third packet this week, 2:13am, eaten over the sink while "
    "swearing it's the last time — I'm not dinner, I'm a cry for help that "
    "comes with seasoning."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    try:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(f"{REVIEW}\n", encoding="utf-8")
    except OSError:
        pass
    print(REVIEW)


if __name__ == "__main__":
    main()
