import os

ENTRY = (
    "Sorry, I read it three days ago while brushing my teeth, wrote the "
    "perfect reply in my head, spat, and apparently sent it down the sink "
    "with the toothpaste."
)


def main() -> None:
    for path in ("/output/entry.txt", "output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(ENTRY)
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")


if __name__ == "__main__":
    main()
