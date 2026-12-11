"""Draw the fridge at 3 a.m.: pickle poker, milk guard, sneaking cake."""

import math
import os
import struct
import zlib

W = H = 1024
px = bytearray(W * H * 3)


def put(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(c)


def rect(x0, y0, x1, y1, c):
    for y in range(max(0, y0), min(H, y1)):
        for x in range(max(0, x0), min(W, x1)):
            put(x, y, c)


def ellipse(cx, cy, rx, ry, c):
    for y in range(cy - ry, cy + ry + 1):
        for x in range(cx - rx, cx + rx + 1):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1:
                put(x, y, c)


def circle(cx, cy, r, c):
    ellipse(cx, cy, r, r, c)


def line(x0, y0, x1, y1, c, w=6):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for s in range(steps + 1):
        x = x0 + (x1 - x0) * s // steps
        y = y0 + (y1 - y0) * s // steps
        circle(x, y, w // 2, c)


def tri(ax, ay, bx, by, cx, cy, c):
    minx, maxx = min(ax, bx, cx), max(ax, bx, cx)
    miny, maxy = min(ay, by, cy), max(ay, by, cy)
    den = (by - cy) * (ax - cx) + (cx - bx) * (ay - cy)
    if den == 0:
        return
    for y in range(miny, maxy + 1):
        for x in range(minx, maxx + 1):
            a = ((by - cy) * (x - cx) + (cx - bx) * (y - cy)) / den
            b = ((cy - ay) * (x - cx) + (ax - cx) * (y - cy)) / den
            if a >= 0 and b >= 0 and a + b <= 1:
                put(x, y, c)


DARK = (10, 14, 34)
WALL = (196, 222, 235)
WALL2 = (150, 190, 212)
SHELF = (235, 245, 250)
GREEN = (28, 110, 62)
PICKLE = (86, 160, 60)
PICKLE_D = (52, 112, 38)
CREAM = (255, 243, 205)
RED = (205, 52, 52)
WHITE = (250, 250, 248)
BLACK = (24, 24, 30)
GOLD = (245, 190, 60)
PINK = (244, 160, 180)
BROWN = (120, 72, 40)


def pickle(cx, cy, flip=1):
    ellipse(cx, cy, 52, 96, PICKLE_D)
    ellipse(cx - 6 * flip, cy - 8, 44, 88, PICKLE)
    for dy in (-52, -8, 38):
        circle(cx - 14 * flip, cy + dy, 7, PICKLE_D)
        circle(cx + 16 * flip, cy + dy + 18, 6, PICKLE_D)
    circle(cx - 16 * flip, cy - 58, 11, WHITE)
    circle(cx + 14 * flip, cy - 58, 11, WHITE)
    circle(cx - 13 * flip, cy - 56, 5, BLACK)
    circle(cx + 17 * flip, cy - 56, 5, BLACK)
    line(cx - 14, cy - 28, cx + 14, cy - 34, BLACK, 5)


def card(x, y, suit):
    rect(x, y, x + 54, y + 76, WHITE)
    rect(x, y, x + 54, y + 5, (200, 200, 205))
    circle(x + 27, y + 38, 13, suit)


def scene():
    rect(0, 0, W, H, DARK)
    # fridge body, open door glow
    rect(92, 60, 932, 964, (70, 96, 120))
    rect(122, 90, 902, 934, WALL)
    rect(122, 90, 902, 210, WALL2)
    # bulb glow
    for r, c in [(190, (255, 240, 180)), (140, (255, 246, 200)), (90, (255, 250, 220))]:
        ellipse(512, 150, r, r // 2, c)
    circle(512, 138, 34, GOLD)
    rect(492, 92, 532, 112, BLACK)
    # clock showing 3:00
    circle(806, 168, 62, WHITE)
    circle(806, 168, 62, WHITE)
    for a in range(12):
        x = 806 + int(48 * math.sin(a * math.pi / 6))
        y = 168 - int(48 * math.cos(a * math.pi / 6))
        circle(x, y, 4, BLACK)
    line(806, 168, 806, 128, BLACK, 7)
    line(806, 168, 846, 168, RED, 9)
    circle(806, 168, 7, BLACK)
    # top shelf: sleepy leftovers
    rect(150, 330, 874, 350, SHELF)
    rect(190, 262, 330, 330, (170, 205, 225))
    rect(190, 262, 330, 284, (120, 165, 195))
    circle(238, 306, 8, BLACK)
    circle(282, 306, 8, BLACK)
    line(244, 322, 276, 322, BLACK, 5)
    # eggs in a tray, one awake
    rect(600, 300, 800, 332, (210, 190, 160))
    for i, ex in enumerate((635, 685, 735, 780)):
        ellipse(ex, 282, 24, 32, CREAM)
        if i == 1:
            circle(ex - 8, 278, 4, BLACK)
            circle(ex + 8, 278, 4, BLACK)
    # poker table on middle shelf
    rect(150, 742, 874, 762, SHELF)
    ellipse(512, 668, 330, 104, (90, 55, 30))
    ellipse(512, 656, 312, 92, GREEN)
    ellipse(512, 656, 250, 66, (36, 130, 74))
    # chips and cards on felt
    for i, c in enumerate((RED, GOLD, (60, 100, 220), RED, GOLD)):
        ellipse(420 + i * 44, 640 + (i % 2) * 26, 20, 10, c)
        ellipse(420 + i * 44, 634 + (i % 2) * 26, 20, 10, c)
    card(330, 600, RED)
    card(640, 596, BLACK)
    card(486, 668, RED)
    # pickles around the table
    pickle(238, 560, 1)
    pickle(786, 560, -1)
    pickle(400, 500, 1)
    pickle(624, 500, -1)
    # arms reaching to chips
    line(282, 610, 392, 648, PICKLE, 20)
    line(742, 610, 632, 648, PICKLE, 20)
    # bottom shelf: milk guard + sneaking cake
    rect(150, 934, 874, 954, SHELF)
    rect(196, 792, 300, 934, WHITE)
    tri(196, 792, 300, 792, 248, 736, (220, 232, 240))
    rect(196, 846, 300, 886, (70, 130, 210))
    circle(228, 822, 8, BLACK)
    circle(268, 822, 8, BLACK)
    line(232, 836, 264, 836, BLACK, 5)
    ellipse(248, 744, 58, 16, (170, 180, 190))  # bottle-cap helmet
    line(330, 742, 330, 934, BROWN, 8)  # toothpick spear
    tri(318, 742, 342, 742, 330, 700, GOLD)
    # cake slice tiptoeing away
    tri(600, 934, 800, 934, 800, 806, PINK)
    tri(600, 934, 800, 934, 800, 880, CREAM)
    circle(800, 800, 26, RED)
    line(792, 778, 816, 752, GREEN, 6)
    circle(742, 884, 8, BLACK)
    line(700, 934, 676, 968, BLACK, 10)
    line(760, 934, 786, 968, BLACK, 10)
    # crumbs trail
    for i in range(6):
        circle(560 - i * 42, 946 - (i % 2) * 8, 7, BROWN)


def write_png(path):
    raw = b"".join(b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3]) for y in range(H))

    def chunk(tag, data):
        body = tag + data
        return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body))

    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(raw, 9))
    png += chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(png)


def main():
    scene()
    os.makedirs("/output", exist_ok=True)
    write_png("/output/entry.png")


if __name__ == "__main__":
    main()
