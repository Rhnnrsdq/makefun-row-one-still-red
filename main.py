"""Write one honest excuse for a missed deadline to $ENTRY_OUTPUT_DIR/entry.txt."""
import os

LINE = (
    "Honestly? I lost Tuesday building a colour-coded tracker of everything due "
    "this week, 47 rows, conditional formatting, and this report was row one. Still red."
)


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
