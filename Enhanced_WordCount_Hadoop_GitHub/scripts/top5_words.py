from pathlib import Path

OUTPUT_FILE = Path("output_enhanced/part-r-00000")

def main():
    if not OUTPUT_FILE.exists():
        raise FileNotFoundError(
            f"Cannot find {OUTPUT_FILE}. Run the Hadoop job first."
        )

    word_counts = []
    with OUTPUT_FILE.open("r", encoding="utf-8") as file:
        for line in file:
            parts = line.strip().split()
            if len(parts) == 2:
                word, count = parts
                word_counts.append((word, int(count)))

    top_five = sorted(word_counts, key=lambda item: (-item[1], item[0]))[:5]
    print("TOP 5 FREQUENT WORDS")
    for word, count in top_five:
        print(f"{word}\t{count}")

if __name__ == "__main__":
    main()
