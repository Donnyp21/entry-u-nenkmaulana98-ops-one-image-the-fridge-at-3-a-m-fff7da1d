#!/usr/bin/env python3
"""The Fridge at 3 A.M. - pure-stdlib PNG rasterizer (zlib + struct)."""
import math, struct, zlib

W = H = 1024
px = bytearray(W * H * 3)

def C(hexs):
    return tuple(int(hexs[i:i+2], 16) for i in (0, 2, 4))

def put(x, y, col):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i+3] = bytes(col)

def rect(x, y, w, h, col):
    for yy in range(max(0, y), min(H, y + h)):
        base = yy * W * 3
        for xx in range(max(0, x), min(W, x + w)):
            i = base + xx * 3
            px[i:i+3] = bytes(col)

def rrect(x, y, w, h, r, col):
    rect(x + r, y, w - 2*r, h, col)
    rect(x, y + r, w, h - 2*r, col)
    for cx, cy in ((x+r, y+r), (x+w-r-1, y+r), (x+r, y+h-r-1), (x+w-r-1, y+h-r-1)):
        circle(cx, cy, r, col)

def circle(cx, cy, r, col):
    for yy in range(cy - r, cy + r + 1):
        dx = int(math.sqrt(max(0, r*r - (yy-cy)**2)))
        rect(cx - dx, yy, 2*dx + 1, 1, col)

def ellipse(cx, cy, rx, ry, col):
    for yy in range(cy - ry, cy + ry + 1):
        t = 1 - ((yy-cy)/ry)**2
        if t < 0: continue
        dx = int(rx * math.sqrt(t))
        rect(cx - dx, yy, 2*dx + 1, 1, col)

def line(x1, y1, x2, y2, col, thick=3):
    steps = max(abs(x2-x1), abs(y2-y1), 1)
    r = max(1, thick // 2)
    for s in range(steps + 1):
        x = x1 + (x2-x1) * s // steps
        y = y1 + (y2-y1) * s // steps
        circle(x, y, r, col)

def tri(p1, p2, p3, col):
    minx = min(p1[0], p2[0], p3[0]); maxx = max(p1[0], p2[0], p3[0])
    miny = min(p1[1], p2[1], p3[1]); maxy = max(p1[1], p2[1], p3[1])
    d = (p2[1]-p3[1])*(p1[0]-p3[0]) + (p3[0]-p2[0])*(p1[1]-p3[1])
    if d == 0: return
    for yy in range(miny, maxy + 1):
        for xx in range(minx, maxx + 1):
            a = ((p2[1]-p3[1])*(xx-p3[0]) + (p3[0]-p2[0])*(yy-p3[1])) / d
            b = ((p3[1]-p1[1])*(xx-p3[0]) + (p1[0]-p3[0])*(yy-p3[1])) / d
            if a >= 0 and b >= 0 and a + b <= 1:
                put(xx, yy, col)

FONT = {
 'A':["01110","10001","10001","11111","10001","10001","10001"],
 'C':["01110","10001","10000","10000","10000","10001","01110"],
 'E':["11111","10000","10000","11110","10000","10000","11111"],
 'F':["11111","10000","10000","11110","10000","10000","10000"],
 'I':["01110","00100","00100","00100","00100","00100","01110"],
 'N':["10001","11001","10101","10011","10001","10001","10001"],
 'V':["10001","10001","10001","10001","10001","01010","00100"],
 'G':["01110","10001","10000","10111","10001","10001","01111"],
 'H':["10001","10001","10001","11111","10001","10001","10001"],
 'K':["10001","10010","10100","11000","10100","10010","10001"],
 'L':["10000","10000","10000","10000","10000","10000","11111"],
 'M':["10001","11011","10101","10101","10001","10001","10001"],
 'O':["01110","10001","10001","10001","10001","10001","01110"],
 'P':["11110","10001","10001","11110","10000","10000","10000"],
 'R':["11110","10001","10001","11110","10100","10010","10001"],
 'S':["01111","10000","10000","01110","00001","00001","11110"],
 'T':["11111","00100","00100","00100","00100","00100","00100"],
 'Z':["11111","00001","00010","00100","01000","10000","11111"],
 '0':["01110","10001","10011","10101","11001","10001","01110"],
 '3':["11110","00001","00001","01110","00001","00001","11110"],
 ':':["00000","00100","00100","00000","00100","00100","00000"],
 '!':["00100","00100","00100","00100","00100","00000","00100"],
 ' ':["00000"]*7,
}

def text(x, y, s, col, scale=3):
    cx = x
    for ch in s.upper():
        glyph = FONT.get(ch, FONT[' '])
        for gy, row in enumerate(glyph):
            for gx, bit in enumerate(row):
                if bit == '1':
                    rect(cx + gx*scale, y + gy*scale, scale, scale, col)
        cx += 6 * scale
    return cx - x

def eyes(cx, cy, gap=16, r=5, look=0, sleepy=False):
    for sgn in (-1, 1):
        ex = cx + sgn * gap
        circle(ex, cy, r + 4, C("ffffff"))
        if sleepy:
            line(ex - r - 2, cy, ex + r + 2, cy, C("263238"), 3)
        else:
            circle(ex + look, cy, r, C("263238"))
            circle(ex + look + 2, cy - 2, 2, C("ffffff"))

def smile(cx, cy, w=22, col=None, flip=False):
    col = col or C("263238")
    for a in range(0, 181, 4):
        t = math.radians(a if not flip else a + 180)
        circle(int(cx + w * math.cos(t)), int(cy + (w//2) * math.sin(t)), 3, col)

INK = C("263238")

def shelf(y):
    rect(96, y, 832, 14, C("b0bec5"))
    rect(96, y, 832, 4, C("eceff1"))
    for x in range(120, 920, 64):
        rect(x, y + 14, 6, 10, C("90a4ae"))

def pickle(cx, cy, tilt, shade, look=0, grin=True):
    # body: stacked circles along a tilted axis
    for t in range(-46, 47, 4):
        x = int(cx + tilt * t / 46)
        r = int(26 * math.sqrt(max(0.05, 1 - (t/58)**2)))
        circle(x, cy + t, r, shade)
    for bx, by in ((-12,-28),(10,-8),(-8,14),(12,32),(0,-40)):
        circle(cx + bx + int(tilt*by/46), cy + by, 4, C("aed581"))
    eyes(cx + int(tilt*-18/46), cy - 18, gap=13, r=4, look=look)
    if grin:
        smile(cx + int(tilt*2/46), cy + 2, w=15)
    else:
        circle(cx, cy + 8, 6, INK)  # shocked O mouth

def card(x, y, suit_col):
    rrect(x, y, 44, 62, 6, C("ffffff"))
    rrect(x + 3, y + 3, 38, 56, 5, C("fafafa"))
    circle(x + 22, y + 24, 9, suit_col)
    tri((x+22, y+40), (x+13, y+22), (x+31, y+22), suit_col)
    rect(x + 20, y + 38, 4, 10, suit_col)

def scene():
    # night kitchen backdrop
    rect(0, 0, W, H, C("10182e"))
    for sx, sy in ((40,60),(70,300),(950,120),(980,420),(30,700),(970,760),(60,940),(940,950)):
        circle(sx, sy, 3, C("fff9c4"))
    # fridge body, door swung open (frame + glowing interior)
    rrect(64, 36, 896, 952, 36, C("78909c"))
    rrect(84, 56, 856, 912, 28, C("cfd8dc"))
    rrect(100, 72, 824, 880, 20, C("e3f2fd"))
    # cold glow gradient bands
    for i in range(10):
        rect(100, 72 + i*88, 824, 44, C("e8f6ff") if i % 2 else C("dff1fd"))
    # top light + rays
    rrect(432, 84, 160, 26, 10, C("fff59d"))
    tri((452, 110), (572, 110), (760, 420), C("fffde7"))
    tri((452, 110), (572, 110), (280, 420), C("fffde7"))
    for yy in range(120, 420, 6):  # soften rays back toward interior tone
        rect(120, yy, 784, 3, C("e6f4fd"))
    # wall clock: 3:00 sharp
    circle(512, 196, 74, C("ffffff"))
    circle(512, 196, 74, C("ffffff"))
    for a in range(0, 360, 30):
        t = math.radians(a)
        circle(int(512 + 62*math.sin(t)), int(196 - 62*math.cos(t)), 4, INK)
    line(512, 196, 512, 148, INK, 7)          # minute hand up
    line(512, 196, 556, 196, C("e53935"), 9)  # hour hand at 3
    circle(512, 196, 8, INK)
    rrect(438, 282, 152, 34, 8, INK)
    text(452, 290, "3:00 AM", C("ffee58"), scale=3)

    shelf(372); shelf(640); shelf(900)

    # --- top shelf left: sleepy eggs in carton ---
    rrect(132, 300, 210, 72, 10, C("d7ccc8"))
    for i, ex in enumerate((172, 232, 292)):
        ellipse(ex, 292, 30, 40, C("fff8e1"))
        eyes(ex, 288, gap=11, r=3, sleepy=True)
        smile(ex, 304, w=9)
    text(316, 238, "Z Z Z", C("5e35b1"), scale=4)

    # --- top shelf right: cheese wedge with holes, smug ---
    tri((700, 372), (880, 372), (880, 262), C("ffca28"))
    tri((700, 372), (880, 372), (880, 262), C("ffca28"))
    for hx, hy, hr in ((812,330,17),(852,292,12),(770,356,10)):
        circle(hx, hy, hr, C("f9a825"))
    eyes(826, 322, gap=15, r=4, look=-4)
    smile(826, 338, w=16)
    # ketchup bottle next to cheese, nervous sweat
    rrect(636, 276, 52, 96, 12, C("c62828"))
    rect(652, 252, 20, 26, C("ef5350"))
    rrect(644, 306, 36, 40, 6, C("ffffff"))
    eyes(662, 322, gap=9, r=3, look=3)
    circle(700, 282, 6, C("4fc3f7")); circle(626, 300, 5, C("4fc3f7"))

    # --- middle shelf left: MILK guard, bottle-cap helmet + toothpick spear ---
    line(300, 640, 300, 430, C("8d6e63"), 6)                    # spear shaft
    tri((300, 398), (284, 438), (316, 438), C("b0bec5"))        # spear tip
    rrect(150, 452, 128, 188, 10, C("ffffff"))                  # carton
    tri((150, 452), (278, 452), (214, 398), C("bbdefb"))        # carton roof
    rect(150, 520, 128, 54, C("42a5f5"))
    text(168, 536, "MILK", C("ffffff"), scale=4)
    eyes(214, 492, gap=20, r=5, look=5)
    line(192, 466, 228, 476, INK, 6)                            # stern brow
    line(236, 466, 200, 476, INK, 6)
    rect(196, 512, 36, 5, INK)                                  # flat mouth
    ellipse(214, 404, 46, 20, C("e53935"))                      # bottle-cap helmet
    for a in range(0, 360, 30):
        t = math.radians(a)
        circle(int(214 + 46*math.cos(t)), int(404 + 18*math.sin(t)), 7, C("c62828"))
    line(278, 540, 300, 520, C("ffffff"), 14)                   # arm gripping spear
    ellipse(178, 646, 26, 9, INK); ellipse(252, 646, 26, 9, INK)  # boots

    # --- middle shelf: pickle poker game (the main event) ---
    rrect(520, 398, 168, 44, 10, C("4e342e"))
    text(548, 408, "POKER", C("ffee58"), scale=4)
    line(548, 398, 548, 372, INK, 3); line(660, 398, 660, 372, INK, 3)
    # four pickles around the table
    pickle(452, 540, -14, C("558b2f"), look=4)            # left, confident
    pickle(768, 540, 14, C("689f38"), look=-4)            # right, sweating
    circle(812, 492, 7, C("4fc3f7")); circle(824, 520, 5, C("4fc3f7"))
    pickle(540, 470, -6, C("7cb342"), look=2)             # back-left
    pickle(684, 470, 6, C("33691e"), look=-2, grin=False) # back-right, shocked
    # table
    ellipse(610, 596, 196, 62, C("5d4037"))
    ellipse(610, 584, 184, 54, C("2e7d32"))
    ellipse(610, 584, 150, 40, C("388e3c"))
    # cards on the table + in pickle hands
    card(548, 548, C("c62828")); card(606, 556, INK); card(660, 548, C("c62828"))
    card(414, 566, INK); card(762, 566, C("c62828"))
    # chip stacks (olive slices as chips!)
    for cx, cols in ((512, ("e53935","fdd835","42a5f5")), (716, ("fdd835","e53935")),
                     (610, ("42a5f5","e53935","fdd835","ab47bc"))):
        for i, cc in enumerate(cols):
            ellipse(cx, 612 - i*11, 24, 9, C(cc))
            ellipse(cx, 612 - i*11, 10, 4, C("ffffff"))
    rrect(520, 398, 168, 44, 10, C("4e342e"))  # sign redrawn over pickles
    text(548, 408, "POKER", C("ffee58"), scale=4)
    text(556, 664, "SHHH!", C("4e342e"), scale=3)

    # --- bottom shelf left: leftover container, lid ajar, one eye peeking ---
    rrect(140, 796, 220, 104, 14, C("b3e5fc"))
    rrect(140, 796, 220, 104, 14, C("b3e5fc"))
    rect(156, 830, 188, 54, C("ffcc80"))                  # mystery leftovers
    for bx, by in ((200,852),(258,842),(312,858)):
        circle(bx, by, 14, C("ffb74d"))
    tri((128, 796), (372, 796), (340, 748), C("81d4fa"))  # lid tilted open
    circle(250, 812, 17, C("ffffff"))
    circle(256, 812, 8, INK)
    circle(259, 808, 3, C("ffffff"))
    text(168, 922, "LEFTOVERS", C("546e7a"), scale=3)

    # --- bottom shelf right: cake slice sneaking away, crumb trail ---
    for i, (cx, cy) in enumerate(((470,884),(512,872),(552,886),(594,874),(634,888))):
        circle(cx, cy, 6 - (i % 3), C("d7a86e"))
    # slice body: wedge with layers
    tri((700, 900), (884, 900), (884, 764), C("f8bbd0"))
    tri((700, 900), (884, 900), (884, 852), C("fff3e0"))
    tri((700, 900), (884, 900), (884, 876), C("8d6e63"))
    rect(884 - 26, 764, 26, 136, C("f48fb1"))             # frosting back
    for fy in range(776, 900, 24):
        circle(884, fy, 13, C("f48fb1"))                  # frosting drips
    circle(858, 748, 24, C("c62828"))                     # cherry on top
    circle(850, 740, 7, C("ffcdd2"))
    line(858, 726, 878, 700, C("33691e"), 5)              # cherry stem
    eyes(812, 830, gap=17, r=5, look=6)                   # glancing at the door
    circle(812, 856, 7, INK)                              # guilty O mouth
    line(748, 884, 724, 916, C("f8bbd0"), 13)             # tiptoe legs
    line(836, 892, 852, 918, C("f8bbd0"), 13)
    ellipse(716, 920, 18, 8, C("6d4c41")); ellipse(862, 922, 18, 8, C("6d4c41"))
    # tiny bindle over shoulder: running away from home
    line(856, 800, 920, 742, C("8d6e63"), 6)
    circle(928, 736, 30, C("90caf9"))
    tri((928, 706), (906, 736), (950, 736), C("64b5f6"))
    text(700, 922, "CAKE", C("ad1457"), scale=3)

    # frosty breath puffs + snowflake sparkles for cold air
    for bx, by, br in ((360,700,16),(392,724,12),(876,660,14),(150,700,12)):
        circle(bx, by, br, C("ffffff"))
        circle(bx + br, by + 6, br - 4, C("ffffff"))
    for sx, sy in ((420,760),(500,700),(900,470),(380,470)):
        line(sx-12, sy, sx+12, sy, C("81d4fa"), 3)
        line(sx, sy-12, sx, sy+12, C("81d4fa"), 3)
        line(sx-8, sy-8, sx+8, sy+8, C("81d4fa"), 3)
        line(sx-8, sy+8, sx+8, sy-8, C("81d4fa"), 3)

def write_png(path):
    raw = b"".join(b"\x00" + bytes(px[y*W*3:(y+1)*W*3]) for y in range(H))
    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xffffffff)
    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(raw, 9))
           + chunk(b"IEND", b""))
    with open(path, "wb") as f:
        f.write(png)
    return len(png)

if __name__ == "__main__":
    scene()
    n = write_png("output.png")
    print(f"output.png {W}x{H} {n} bytes")
