import os

ENTRY = (
    "Sorry I'm late — my houseplant staged an intervention about my "
    "work-life balance and hid my keys until I listened."
)


def main():
    assert 1 <= len(ENTRY) <= 140
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
