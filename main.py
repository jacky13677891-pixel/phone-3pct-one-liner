"""Phone-at-3-percent one-liner for make.fun."""
import os

# A dying phone's last instructions, in short pieces.
FRAGMENTS = [
    "Tell the charger I loved it, ",
    "tell the group chat nothing, ",
    "and whatever you do, ",
    "don't let my owner open the camera flash now.",
]
LINE = "".join(FRAGMENTS)
MAX_CHARS = 140


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError("phone line is outside the character gate")
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
