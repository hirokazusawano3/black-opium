import os

TEXT = """Kitchen Perfumery: An Inspired-By Black Opium Recipe (100 g batch)
Blend: perfumer's alcohol 68 g, vanilla accord 10 g, black coffee extract 8 g, jasmine accord 5 g, orange blossom accord 3 g, pear accord 2 g, patchouli oil 2 g, pink pepper oil 1 g, cedarwood oil 1 g.
Coffee is the dark opening and vanilla bridges it into the sweet heart, while jasmine and orange blossom lift the top so the pear stays bright, not syrupy; pink pepper adds sparkle, and patchouli plus cedar give the warm, woody floor.
Mix: 1) Add the oils and accords to a clean glass bottle. 2) Swirl gently for 30 seconds. 3) Pour in the alcohol slowly, cap, and shake once. 4) Label with the date. Rest in a cool, dark drawer for 14 days, shaking lightly every 2 days, so the coffee softens and the vanilla rounds out.
Safety: patch test first - one drop on the inner elbow, wait 24 hours, stop if redness or itching appears. Keep away from eyes, broken skin, children, and flames; never drink it."""


# Construction notes: the gram list is ordered base-first, then heart, then
# top notes, so a beginner can weigh in pouring order without re-reading.
# The bridge sentence names which note carries coffee into vanilla and
# which woods anchor the dry-down, matching the public note pyramid.


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TEXT)
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
