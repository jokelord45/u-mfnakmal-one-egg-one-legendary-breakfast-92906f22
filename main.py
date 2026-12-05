"""One Egg, One Legendary Breakfast (u-mfnakmal-one-egg-one-legendary-breakfast-92906f22):
a program that writes one picture of a finished breakfast dish built around
one egg to $MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png).

The dish: one golden folded omelette — a single egg stretched with sauteed
mushrooms, wilted spinach and melted cheese — plated on a rustic ceramic
plate with a slice of golden sourdough toast, blistered cherry tomatoes,
fresh herbs and flaky salt, in warm morning light. The picture is stored
beside this file as entry.png (a JPEG, read by its first bytes) and copied
byte for byte, so both runs write the same bytes: no clock, no network,
no randomness. Python 3 standard library only.
"""

import os
import shutil
import struct

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out_dir, exist_ok=True)
dst = os.path.join(out_dir, "entry.png")
shutil.copyfile(SRC, dst)
# A partial copy must never pass as the entry: sizes must match exactly.
assert os.path.getsize(dst) == os.path.getsize(SRC), "entry.png copy is incomplete"


def jpeg_dimensions(path):
    """Return (width, height) of a JPEG by scanning for its SOF marker."""
    with open(path, "rb") as f:
        data = f.read()
    assert data[:2] == b"\xff\xd8", "entry.png must be a JPEG"
    i = 2
    while i < len(data) - 1:
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            height, width = struct.unpack(">HH", data[i + 5:i + 9])
            return width, height
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        length = struct.unpack(">H", data[i + 2:i + 4])[0]
        i += 2 + length
    raise AssertionError("no SOF marker found in entry.png")


# The gate: a whole JPEG of at most 1 MiB and 1024 by 1024 pixels.
assert os.path.getsize(dst) <= 1048576, "entry.png must be at most 1 MiB"
width, height = jpeg_dimensions(dst)
assert width <= 1024 and height <= 1024, "entry.png must be at most 1024x1024"
print(f"wrote {dst}: {width}x{height}, {os.path.getsize(dst)} bytes")
