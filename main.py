"""Write one Yelp-style review in the voice of a pack of instant noodles."""

import os

REVIEW = (
    "★★☆☆☆ Third boil this week, 2:07 a.m., eaten from the pot over an essay "
    "due at nine with Tuesday's fork — he calls it cooking, I call it a "
    "hostage situation with seasoning. Would not be boiled again."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(REVIEW)


if __name__ == "__main__":
    main()
