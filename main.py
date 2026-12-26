"""Entry program: copy the committed golf card to /output/entry.png.

The card is rendered at build time by render.py so this program needs
nothing beyond the standard library in the grading sandbox.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "card.png")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")
    size = os.path.getsize("/output/entry.png")
    assert 0 < size <= 1048576, size
    print(f"wrote /output/entry.png ({size} bytes)")


if __name__ == "__main__":
    main()
