"""Baccarat Rouge 540: Write the Home Recipe.

Writes one DIY inspired-by recipe for Baccarat Rouge 540 to
/output/entry.txt (1-1000 chars, UTF-8). stdlib only.
"""

import os

ENTRY = """Baccarat Rouge 540 - Home Inspired-By Blend (10 mL EDP, 20%)

Concentrate: 40 drops (2.0 mL). Mix base to top.
Base: fir balsam absolute 4, cedarwood Atlas 4, oakmoss absolute 10% 2, ethyl maltol 10% (sugar-cane sweetness) 4.
Heart: amberwood (cedarwood Virginia) 10, Ambroxan 10% 6, ambrette seed absolute 10% (ambergris accord) 4.
Top: saffron absolute 10% 4, jasmine sambac absolute 2.
Macerate the concentrate 14 days in amber glass, cool and dark, swirling daily.
Dilute: add 8.0 mL perfumer's alcohol (96%), shake, macerate 4 more weeks, then chill 48 h, filter, rest 2 days. Six weeks total.
Wear: 1-2 sprays on pulse points. Warm, sweet saffron-amber over balsam and cedar.
Safety: patch-test on the inner arm 24 h first. Alcohol is flammable: no flame, ventilate well, keep out of eyes and off broken skin. Oakmoss stays at a 10% dilution, within IFRA limits.
Store cool, dark and upright; use within 12 months. Source absolutes from a perfumery supplier."""


def main() -> None:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text.strip()) <= 1000, f"entry {len(text.strip())} chars"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
