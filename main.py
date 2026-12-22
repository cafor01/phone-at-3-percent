from pathlib import Path


LINE = "I'm at 3%. I turned off location sharing. If you get lost, please do it near an outlet."
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    if not LINE or len(LINE) > 140 or not LINE.strip() or "\n" in LINE or "\r" in LINE:
        raise ValueError("The entry must be one nonblank line of at most 140 characters.")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
