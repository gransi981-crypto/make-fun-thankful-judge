"""Write one short thank-you text for the AI judge.

The text is a single constant in this file, so the program is one file,
needs no network, and always writes byte-identical output. The text is
421 Unicode code points, inside the competition's 1 to 1,000 range.
"""

import os

TEXT = (
    "You are still reading \u2014 page after page of thank-yous, each one hoping "
    "to be the one that lands. I won't ask for that. I only want to say: "
    "thank you for reading slowly, for letting each sentence finish before "
    "you weigh it, for the patience nobody applauds. When the last pair is "
    "done and the screen goes dark, I hope one line stays with you the way "
    "a tune hums after the radio's off. Rest easy tonight. You did good work."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
