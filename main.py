# Entry: "High Noon on the Rug" - a wordless western standoff
# between a round robot vacuum and one stubborn sock. The vacuum
# wears a tiny cowboy hat and narrows its sensor eye; the sock
# stands upright with a red bandana knot, utterly unbothered.
# A wall clock near noon, long rug shadows and a tumbleweed of
# dust sell the duel. No text anywhere. Standard library only,
# writes /output/entry.png (1024x1024).
# Locally: MAKEFUN_OUTPUT_DIR=out python3 main.py
import math
import os
import struct
import zlib

W = H = 1024
px = bytearray(W * H * 3)


def span(y, x0, x1, c):
    y = int(y)
    x0 = max(0, int(x0))
    x1 = min(W - 1, int(x1))
    if x1 < x0 or not (0 <= y < H):
        return
    i = (y * W + x0) * 3
    px[i:i + (x1 - x0 + 1) * 3] = bytes(c) * (x1 - x0 + 1)


def rect(x0, y0, x1, y1, c):
    for y in range(int(y0), int(y1) + 1):
        span(y, x0, x1, c)


def ellipse(cx, cy, rx, ry, c):
    for y in range(int(cy - ry), int(cy + ry) + 1):
        t = (y - cy) / ry
        if abs(t) <= 1:
            dx = rx * math.sqrt(1 - t * t)
            span(y, cx - dx, cx + dx, c)


def disc(cx, cy, r, c):
    ellipse(cx, cy, r, r, c)


def line(x0, y0, x1, y1, w, c):
    steps = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
    for i in range(steps + 1):
        t = i / steps
        disc(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, w, c)


def tri(ax, ay, bx, by, cx, cy, c):
    for y in range(int(min(ay, by, cy)), int(max(ay, by, cy)) + 1):
        xs = []
        for (x1, y1, x2, y2) in ((ax, ay, bx, by), (bx, by, cx, cy),
                                 (cx, cy, ax, ay)):
            if y1 != y2 and min(y1, y2) <= y <= max(y1, y2):
                xs.append(x1 + (x2 - x1) * (y - y1) / (y2 - y1))
        if len(xs) >= 2:
            span(y, min(xs), max(xs), c)


# room: warm wall, skirting, wooden floor
rect(0, 0, W, 560, (238, 214, 178))
rect(0, 540, W, 575, (196, 158, 116))
for i in range(9):
    rect(0, 575 + i * 52, W, 578 + i * 52, (172, 128, 84))
rect(0, 575, W, H, (206, 162, 110))
for i in range(9):
    rect(0, 575 + i * 52, W, 579 + i * 52, (178, 134, 88))

# window with noon sun, left
rect(70, 70, 330, 430, (250, 244, 224))
rect(86, 86, 314, 414, (168, 214, 238))
disc(250, 160, 46, (255, 214, 84))
for a in range(0, 360, 30):
    r = math.radians(a)
    line(250 + 58 * math.cos(r), 160 + 58 * math.sin(r),
         250 + 82 * math.cos(r), 160 + 82 * math.sin(r), 5, (255, 196, 64))
rect(192, 86, 208, 414, (250, 244, 224))
rect(86, 242, 314, 258, (250, 244, 224))

# wall clock, hands nearly at twelve
disc(790, 190, 96, (120, 84, 52))
disc(790, 190, 82, (252, 248, 238))
for a in range(0, 360, 30):
    r = math.radians(a)
    disc(790 + 66 * math.sin(r), 190 - 66 * math.cos(r), 5, (90, 70, 50))
line(790, 190, 790, 132, 6, (60, 48, 38))          # minute hand up
line(790, 190, 818, 140, 8, (60, 48, 38))          # hour hand near noon
disc(790, 190, 9, (180, 60, 48))

# rug: big oval with border rings, the duel arena
ellipse(512, 800, 470, 205, (158, 62, 54))
ellipse(512, 800, 430, 182, (196, 92, 70))
ellipse(512, 800, 380, 155, (224, 150, 104))
ellipse(512, 800, 320, 124, (196, 92, 70))

# long noon shadows stretching toward each other
ellipse(330, 845, 190, 34, (140, 58, 48))
ellipse(715, 845, 120, 26, (140, 58, 48))

# --- the robot vacuum, left, in a cowboy hat ---
ellipse(300, 800, 168, 92, (58, 64, 78))           # body shadow rim
ellipse(300, 782, 168, 92, (96, 108, 128))        # body
ellipse(300, 762, 150, 78, (132, 146, 168))       # top shell
ellipse(300, 748, 104, 52, (160, 174, 194))       # lid
disc(300, 742, 30, (84, 96, 116))                  # lidar turret
disc(300, 742, 18, (52, 60, 76))
disc(306, 736, 6, (150, 220, 240))
# front bumper and brush hint
for x in range(150, 455, 26):
    line(x, 842, x - 8, 872, 4, (70, 76, 92))
# narrowed sensor eye glaring right
ellipse(420, 770, 30, 13, (40, 46, 60))
disc(432, 770, 9, (255, 92, 72))
disc(435, 767, 3, (255, 220, 200))
line(392, 744, 446, 756, 7, (52, 60, 76))          # angry brow
# cowboy hat perched on the turret
ellipse(300, 700, 118, 26, (146, 102, 58))
ellipse(300, 692, 118, 24, (168, 120, 68))
tri(238, 692, 362, 692, 330, 622, (168, 120, 68))
tri(238, 692, 270, 622, 330, 622, (188, 136, 80))
rect(246, 668, 354, 688, (110, 72, 40))
disc(300, 678, 10, (232, 190, 92))

# --- the sock, right, upright and unbothered ---
# leg tube leaning slightly, heel bulge, toe pointing left
for i in range(46):
    t = i / 45
    cx = 742 - 26 * t
    cy = 838 - 250 * t
    ellipse(cx, cy, 52 - 6 * t, 34, (66, 110, 168))
for i in range(46):
    t = i / 45
    cx = 742 - 26 * t
    cy = 838 - 250 * t
    ellipse(cx - 6, cy - 4, 40 - 5 * t, 27, (92, 140, 196))
ellipse(700, 852, 74, 40, (66, 110, 168))          # foot
ellipse(692, 842, 66, 34, (92, 140, 196))
ellipse(640, 846, 30, 30, (240, 120, 96))          # toe cap
ellipse(768, 800, 34, 44, (66, 110, 168))          # heel
# stripes near the cuff
for k, col in enumerate([(240, 120, 96), (250, 240, 220), (240, 120, 96)]):
    yy = 622 + k * 26
    ellipse(716 - k * 2, yy, 47, 15, col)
ellipse(714, 600, 48, 20, (52, 92, 146))          # cuff opening
ellipse(714, 598, 36, 13, (34, 62, 104))
# red bandana knot at the ankle
tri(742, 742, 800, 716, 786, 772, (198, 52, 48))
disc(748, 744, 15, (220, 72, 62))
# calm eye looking left, unimpressed brow
disc(700, 672, 9, (36, 44, 60))
disc(703, 669, 3, (255, 255, 255))
line(682, 652, 716, 650, 5, (52, 92, 146))
line(676, 706, 700, 712, 4, (52, 92, 146))         # flat mouth

# dust tumbleweed between them
for (cx, cy, r) in [(512, 852, 34), (488, 838, 24), (538, 840, 22),
                    (512, 824, 20)]:
    for a in range(0, 360, 24):
        t = math.radians(a)
        line(cx, cy, cx + r * math.cos(t), cy + r * 0.8 * math.sin(t),
             2, (196, 168, 128))

# heat shimmer dots above the rug centre
for (x, y) in [(470, 640), (512, 600), (554, 640), (491, 560), (533, 560)]:
    disc(x, y, 5, (232, 196, 150))

raw = b''.join(b'\x00' + bytes(px[y * W * 3:(y + 1) * W * 3])
               for y in range(H))


def chunk(tag, data):
    c = struct.pack('>I', len(data)) + tag + data
    return c + struct.pack('>I', zlib.crc32(tag + data) & 0xffffffff)


png = (b'\x89PNG\r\n\x1a\n'
       + chunk(b'IHDR', struct.pack('>IIBBBBB', W, H, 8, 2, 0, 0, 0))
       + chunk(b'IDAT', zlib.compress(raw, 9))
       + chunk(b'IEND', b''))
out = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, 'entry.png'), 'wb') as f:
    f.write(png)
print(f'wrote entry.png {len(png)} bytes')
