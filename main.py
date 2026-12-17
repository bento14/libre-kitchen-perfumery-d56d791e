"""Kitchen Perfumery: an inspired-by Libre recipe in grams.

Writes the entry text to /output/entry.txt (the bounty gate allows
1-800 UTF-8 characters). Original home blend from the public notes
only; not the proprietary formula.
"""

import os

ENTRY = """Libre-Inspired Kitchen Perfume (30.0g bottle)
Original inspired-by blend, not the proprietary formula. Weigh skin-safe fragrance oils into a dark spray bottle on a 0.1g scale: base first, then heart, then top, pressing tare after each oil.
Top: mandarin 0.6g, blackcurrant 0.3g, petitgrain 0.3g, lavender 0.3g (1.5g)
Heart: lavender 0.7g, orange blossom 0.8g, jasmine 0.4g (1.9g)
Base: musk 0.6g, vanilla 0.5g, cedar 0.3g, ambergris 0.2g (1.6g)
Oils total 5.0g. Add perfumer's alcohol 25.0g (30.0g total), cap and shake 30 seconds.
Label and date it. Macerate 14 days in a cool, dark cupboard, shaking once a day.
Patch test: dab finished perfume on your inner forearm, wait 24 hours, and do not use it if skin turns red or itchy. Keep off broken skin, out of eyes, away from flames.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
