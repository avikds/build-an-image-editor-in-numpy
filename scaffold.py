"""
Build an Image Editor in NumPy scaffold.

Run this with: python scaffold.py
Uses functions defined in model.py.
"""

from model import *  # noqa: F401, F403 (pulls in your solution functions)

"""Build an Image Editor in NumPy: the finished editor at work on a small drawn picture.

Prints the picture as text (dark characters stand for dark pixels), applies three lists of edits with
edit_image, and prints what changed. Runs in under a second.
"""
import numpy as np


def make_scene():
    """A small picture of a red house under a blue sky: a uint8 array of shape (48, 64, 3)."""
    rows = np.arange(48)[:, None]
    cols = np.arange(64)[None, :]
    picture = np.zeros((48, 64, 3), dtype=np.uint8)
    picture[:, :, 0] = 90 + 2 * rows
    picture[:, :, 1] = 150 + rows
    picture[:, :, 2] = 235
    picture[(rows - 10) ** 2 + (cols - 52) ** 2 <= 36] = (255, 214, 64)
    picture[rows >= 26 + (cols - 12) ** 2 // 40] = (96, 160, 88)
    picture[36:] = (70, 130, 62)
    picture[24:40, 22:40] = (200, 60, 50)
    picture[(rows >= 15) & (rows < 24) & (abs(2 * cols - 61) <= 2 * (rows - 13))] = (110, 60, 40)
    picture[31:40, 29:33] = (90, 50, 30)
    picture[27:31, 24:28] = (250, 240, 180)
    picture[27:31, 34:38] = (250, 240, 180)
    return picture


def as_text(picture):
    """One character per pixel, every second row: '@' is dark and ' ' is bright."""
    ramp = np.array(list("@%#*+=-:. "))
    gray = to_grayscale(to_float(picture))
    levels = np.minimum((gray * len(ramp)).astype(int), len(ramp) - 1)
    return "\n".join("    " + "".join(row) for row in ramp[levels[::2]])


def main():
    photo = make_scene()
    original = photo.copy()
    print(f"[1] the picture: shape {photo.shape}, type {photo.dtype}, values {photo.min()} to {photo.max()}")
    print(as_text(photo))

    red, blue = (200 / 255, 60 / 255, 50 / 255), (0.20, 0.35, 0.80)
    wall = color_mask(to_float(photo), red, 0.1)
    print(f"\n[2] the wall: {int(wall.sum())} of {wall.size} pixels are close to the red of the house")

    edits = {
        "blue house": [("recolor", {"color": red, "new_color": blue, "tolerance": 0.1})],
        "close-up, mirrored, more contrast": [
            ("crop", {"top": 12, "left": 14, "height": 32, "width": 40}),
            ("flip", {"direction": "horizontal"}),
            ("light", {"brightness": 0.05, "contrast": 1.4}),
        ],
        "soft gray, on its side": [("gray", {}), ("blur", {"radius": 2}), ("rotate", {"turns": 1})],
    }
    print("\n[3] three edits")
    for name, operations in edits.items():
        result = edit_image(photo, operations)
        means = to_float(result).mean(axis=(0, 1))
        print(f"    {name}: shape {result.shape}, mean red {means[0]:.3f}, green {means[1]:.3f}, blue {means[2]:.3f}")

    changed = (edit_image(photo, edits["blue house"]) != photo).any(axis=2)
    print(f"\n[4] recoloring changed {int(changed.sum())} pixels, all of them on the wall: {bool((changed == wall).all())}")
    print(f"    the original picture is untouched: {bool((photo == original).all())}")
    print("\n[5] the close-up")
    print(as_text(edit_image(photo, edits["close-up, mirrored, more contrast"])))


if __name__ == "__main__":
    main()

