"""Friday 4 December 2026 - the world's news drawn on one broadsheet page.

Pillow only, system fonts, no network, no randomness, no clock: two runs write
identical bytes. Every story below was reported on 4 December 2026 (or late on
3 December and carried by the 4 December editions); the source line at the foot
names the outlets the page was compiled from.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

SIDE = 1024
HERE = Path(__file__).resolve().parent
OUT = HERE / "entry.png"

PAPER = "#f8f3e6"
INK = "#161b1f"
BODY = "#2b353c"
GREY = "#5d666a"
RULE = "#c9bfa6"
RED = "#a23129"
BLUE = "#1f4e68"
GOLD = "#a97f2c"
TEAL = "#2b6159"
GREEN = "#3f6b46"

FACES = {
    "sans": "/usr/share/fonts/opentype/urw-base35/NimbusSans-Regular.otf",
    "sansb": "/usr/share/fonts/opentype/urw-base35/NimbusSans-Bold.otf",
    "narrow": "/usr/share/fonts/opentype/urw-base35/NimbusSansNarrow-Regular.otf",
    "narrowb": "/usr/share/fonts/opentype/urw-base35/NimbusSansNarrow-Bold.otf",
    "serif": "/usr/share/fonts/opentype/urw-base35/NimbusRoman-Regular.otf",
    "serifb": "/usr/share/fonts/opentype/urw-base35/NimbusRoman-Bold.otf",
    "serifi": "/usr/share/fonts/opentype/urw-base35/NimbusRoman-Italic.otf",
}

_CACHE = {}


def face(kind, px):
    px = int(round(px))
    key = (kind, px)
    if key not in _CACHE:
        _CACHE[key] = ImageFont.truetype(FACES[kind], px)
    return _CACHE[key]


canvas = Image.new("RGB", (SIDE, SIDE), PAPER)
pen = ImageDraw.Draw(canvas)
TRACKED = []  # every text box, for the overflow audit at the end


def text(x, y, s, kind="sans", px=11, fill=INK, anchor="la", track=0.0):
    f = face(kind, px)
    if track:
        total = sum(pen.textlength(ch, font=f) + track for ch in s) - track
        cx = x - total if anchor == "ra" else x
        for ch in s:
            pen.text((cx, y), ch, font=f, fill=fill, anchor="la")
            cx += pen.textlength(ch, font=f) + track
        TRACKED.append((x - total if anchor == "ra" else x, y, cx, y + px, s))
        return cx
    pen.text((x, y), s, font=f, fill=fill, anchor=anchor)
    TRACKED.append((x, y, x + pen.textlength(s, font=f), y + px, s))
    return x + pen.textlength(s, font=f)


def height(s, kind, px):
    return face(kind, px).getbbox(s)[3]


def wrap(s, kind, px, width):
    f = face(kind, px)
    rows, row = [], ""
    for word in s.split():
        trial = word if not row else row + " " + word
        if pen.textlength(trial, font=f) <= width:
            row = trial
        else:
            if row:
                rows.append(row)
            row = word
    if row:
        rows.append(row)
    return rows


def lines(x, y, rows, kind, px, fill=BODY, lead=None, anchor="la"):
    lead = lead or px + 2
    for i, row in enumerate(rows):
        text(x, y + i * lead, row, kind, px, fill, anchor)
    return y + len(rows) * lead


def rule(x0, y, x1, colour=RULE, weight=1):
    pen.rectangle([x0, y, x1, y + weight - 1], fill=colour)


def panel(x, y, w, h, colour="#e9e2d1"):
    pen.rectangle([x, y, x + w - 1, y + h - 1], fill=colour)


def scene_at(fn, x, y, w, h):
    """Draw a scene on its own canvas and paste it, so nothing spills past its box."""
    global canvas, pen
    outer_canvas, outer_pen = canvas, pen
    mark = len(TRACKED)
    canvas = Image.new("RGB", (w, h), PAPER)
    pen = ImageDraw.Draw(canvas)
    fn(0, 0, w, h)
    outer_canvas.paste(canvas, (x, y))
    canvas, pen = outer_canvas, outer_pen
    for i in range(mark, len(TRACKED)):
        bx0, by0, bx1, by1, s = TRACKED[i]
        TRACKED[i] = (bx0 + x, by0 + y, bx1 + x, by1 + y, s)


# ---------------------------------------------------------------- scenes ----

def scene_hormuz(x, y, w, h):
    """A tanker listing in the strait, missile trail, smoke, burning oil."""
    panel(x, y, w, h, "#e5ddc9")
    sky_top, sky_bot = "#cfd6cd", "#efe7cf"
    for i in range(h // 2):
        t = i / max(1, h // 2)
        pen.line([x, y + i, x + w, y + i], fill=_mix(sky_top, sky_bot, t))
    sea_y = y + int(h * 0.58)
    pen.rectangle([x, sea_y, x + w, y + h], fill="#2c5a6b")
    for i in range(4):
        wx = x + 12 + i * 34
        pen.line([wx, sea_y + 10 + i * 9, wx + 42, sea_y + 10 + i * 9], fill="#3d7182")
    # hull, bow raised, stern low
    hx, hy = x + int(w * 0.10), sea_y - 6
    pen.polygon([(hx, hy), (hx + int(w * 0.52), hy - 22), (hx + int(w * 0.56), hy + 14),
                 (hx + 8, hy + 20)], fill="#3a3128")
    pen.polygon([(hx + 6, hy + 2), (hx + int(w * 0.50), hy - 18), (hx + int(w * 0.50), hy - 10),
                 (hx + 10, hy + 8)], fill=RED)
    pen.rectangle([hx + int(w * 0.40), hy - 34, hx + int(w * 0.48), hy - 16], fill="#c9bfa8")
    pen.rectangle([hx + int(w * 0.43), hy - 44, hx + int(w * 0.45), hy - 34], fill="#7a6d58")
    # smoke plume
    for i, (dx, dy, r) in enumerate(((0.44, -52, 9), (0.50, -66, 12), (0.57, -82, 15), (0.65, -96, 17))):
        pen.ellipse([x + int(w * dx) - r, hy + dy - r, x + int(w * dx) + r, hy + dy + r],
                    fill="#8e8a80" if i % 2 else "#a9a396")
    # missile trail from the right
    pen.line([x + w - 6, y + 14, x + int(w * 0.60), y + int(h * 0.30)], fill="#f0e2b8", width=3)
    pen.polygon([(x + int(w * 0.60), y + int(h * 0.30)),
                 (x + int(w * 0.58), y + int(h * 0.26)),
                 (x + int(w * 0.62), y + int(h * 0.27))], fill="#7c2c22")
    # burning slick
    pen.ellipse([x + int(w * 0.56), sea_y + 6, x + int(w * 0.74), sea_y + 20], fill="#a23129")
    pen.ellipse([x + int(w * 0.60), sea_y + 2, x + int(w * 0.68), sea_y + 10], fill="#d1702f")


def scene_kyiv(x, y, w, h):
    """Night skyline with a golden dome, drone, smoke and a mourning candle."""
    panel(x, y, w, h, "#1c2733")
    for i in range(28):
        px_, py_ = x + (i * 37) % w, y + (i * 19) % int(h * 0.55)
        pen.point([px_, py_], fill="#d8d2bd")
    ground = y + int(h * 0.72)
    # skyline blocks
    blocks = ((0.02, 0.20, 0.10), (0.16, 0.26, 0.13), (0.30, 0.16, 0.08), (0.50, 0.24, 0.11), (0.66, 0.18, 0.09), (0.78, 0.30, 0.14))
    for fx, fw, fh in blocks:
        bx = x + int(w * fx)
        bw = int(w * fw)
        bh = int(h * fh)
        pen.rectangle([bx, ground - bh, bx + bw, ground], fill="#2c3b48")
        for k in range(3):
            for j in range(2):
                pen.rectangle([bx + 5 + k * 9, ground - bh + 6 + j * 11,
                               bx + 8 + k * 9, ground - bh + 11 + j * 11], fill="#e8c46a")
    # golden dome with cross
    gx, gy = x + int(w * 0.60), ground - int(h * 0.20)
    pen.ellipse([gx - 16, gy - 14, gx + 16, gy + 12], fill=GOLD)
    pen.rectangle([gx - 12, gy + 8, gx + 12, ground], fill="#33424f")
    pen.line([gx, gy - 30, gx, gy - 16], fill=GOLD, width=2)
    pen.line([gx - 5, gy - 26, gx + 5, gy - 26], fill=GOLD, width=2)
    # smoke over the left block
    for i, r in enumerate((8, 12, 16, 20)):
        cx, cy = x + int(w * 0.22) + i * 6, ground - int(h * 0.30) - i * 12
        pen.ellipse([cx - r, cy - r, cx + r, cy + r], fill="#4a5561" if i % 2 else "#5d6873")
    # drone silhouette
    dx, dy = x + int(w * 0.30), y + int(h * 0.20)
    pen.polygon([(dx, dy), (dx + 30, dy + 8), (dx + 30, dy + 18), (dx, dy + 26)], fill="#0f151b")
    pen.line([dx + 4, dy + 2, dx + 26, dy - 8], fill="#0f151b", width=2)
    pen.line([dx + 4, dy + 24, dx + 26, dy + 34], fill="#0f151b", width=2)
    # candle, lower right
    cx, cy = x + w - 30, y + h - 26
    pen.rectangle([cx - 5, cy - 22, cx + 5, cy + 8], fill="#e8dcc0")
    pen.ellipse([cx - 4, cy - 34, cx + 4, cy - 20], fill="#f0b34a")
    text(x + 10, y + 8, "DAY OF MOURNING", "sansb", 9, "#e8dcc0", track=1.0)


def scene_bitcoin(x, y, w, h):
    """A market panel: candles falling, a coin, the arrow down."""
    panel(x, y, w, h, "#152029")
    for i in range(6):
        gy = y + 18 + i * int((h - 36) / 5)
        pen.line([x + 8, gy, x + w - 8, gy], fill="#243643")
    # candles
    for i, (top, bot, up) in enumerate(((0.30, 0.44, 1), (0.38, 0.56, 0), (0.46, 0.62, 0), (0.56, 0.74, 0), (0.66, 0.86, 0))):
        cx = x + 18 + i * 22
        top_y = y + int(h * top)
        bot_y = y + int(h * bot)
        col = GREEN if up else RED
        pen.line([cx, top_y - 6, cx, bot_y + 6], fill=col, width=2)
        pen.rectangle([cx - 6, top_y, cx + 6, bot_y], fill=col)
    # coin
    ex, ey = x + w - 46, y + 34
    pen.ellipse([ex - 22, ey - 22, ex + 22, ey + 22], fill="#c9922f")
    pen.ellipse([ex - 18, ey - 18, ex + 18, ey + 18], outline="#f4e2ad", width=2)
    text(ex - 8, ey - 13, "B", "serifb", 26, "#f4e2ad")
    # falling arrow
    pen.line([x + 12, y + int(h * 0.18), x + 100, y + int(h * 0.94)], fill="#e0755f", width=3)
    pen.line([x + 100, y + int(h * 0.94), x + 86, y + int(h * 0.90)], fill="#e0755f", width=3)
    pen.line([x + 100, y + int(h * 0.94), x + 96, y + int(h * 0.80)], fill="#e0755f", width=3)


def scene_gaza(x, y, w, h):
    """Flooded tent camp under rain."""
    panel(x, y, w, h, "#cfd3d1")
    pen.rectangle([x, y + int(h * 0.62), x + w, y + h], fill="#6f7f7d")
    for i in range(16):
        rx = x + (i * 23) % w
        pen.line([rx, y + 6, rx - 6, y + int(h * 0.55)], fill="#aeb9ba", width=1)
    # tents
    for i, (fx, fw, fh) in enumerate(((0.04, 0.24, 0.34), (0.30, 0.22, 0.28), (0.56, 0.26, 0.32), (0.78, 0.18, 0.24))):
        bx = x + int(w * fx)
        bw = int(w * fw)
        bh = int(h * fh)
        base = y + int(h * 0.72) + (i % 2) * 6
        pen.polygon([(bx, base), (bx + bw // 2, base - bh), (bx + bw, base)], fill="#efe9d8" if i % 2 else "#e2dccb")
        pen.line([(bx + bw // 2, base - bh), (bx + bw // 2, base - bh // 3)], fill="#9b9482", width=1)
        pen.polygon([(bx + bw // 2 - 6, base), (bx + bw // 2 + 6, base), (bx + bw // 2 + 3, base - bh // 3),
                     (bx + bw // 2 - 3, base - bh // 3)], fill="#4a5350")
    # flood water
    for i in range(3):
        wy = y + int(h * 0.80) + i * 8
        pen.line([x + 6, wy, x + w - 6, wy], fill="#9fb4b3", width=2)
    # aid crate
    pen.rectangle([x + w - 52, y + int(h * 0.60), x + w - 18, y + int(h * 0.74)], fill="#b98a3f")
    text(x + w - 48, y + int(h * 0.62), "AID", "sansb", 9, "#3a2d18", track=0.8)


def scene_knesset(x, y, w, h):
    """A government building, a flag, a ballot box - Israel's coalition talks."""
    panel(x, y, w, h, "#e8e2d2")
    pen.rectangle([x, y + int(h * 0.78), x + w, y + h], fill="#d8cfb7")
    # building
    bx, bw = x + int(w * 0.10), int(w * 0.52)
    by = y + int(h * 0.30)
    pen.rectangle([bx, by, bx + bw, y + int(h * 0.78)], fill="#efeade")
    pen.rectangle([bx, by, bx + bw, by + 8], fill="#8d8574")
    for i in range(5):
        cx = bx + 8 + i * (bw - 16) // 5
        pen.rectangle([cx, by + 14, cx + (bw - 32) // 6, y + int(h * 0.78) - 6], fill="#b9b09a")
    # flag
    fx, fy = bx + bw - 6, by - 40
    pen.line([fx, fy, fx, y + int(h * 0.78)], fill="#4a463d", width=2)
    pen.rectangle([fx, fy, fx + 38, fy + 26], fill="#f4f1e6")
    pen.rectangle([fx, fy + 4, fx + 38, fy + 8], fill="#22509b")
    pen.rectangle([fx, fy + 19, fx + 38, fy + 23], fill="#22509b")
    pen.line([fx + 19, fy + 9, fx + 23, fy + 18], fill="#22509b", width=2)
    pen.line([fx + 23, fy + 9, fx + 19, fy + 18], fill="#22509b", width=2)
    # ballot box
    bx2, by2 = x + int(w * 0.72), y + int(h * 0.44)
    pen.rectangle([bx2, by2, bx2 + 46, y + int(h * 0.78)], fill="#9d927c")
    pen.rectangle([bx2 + 6, by2 - 6, bx2 + 40, by2 + 2], fill="#6f6653")
    pen.rectangle([bx2 + 16, by2 - 26, bx2 + 30, by2 - 6], fill="#f4f1e6")
    pen.line([bx2 + 18, by2 - 16, bx2 + 28, by2 - 16], fill="#22509b", width=1)
    text(x + 10, y + 8, "COALITION TALKS", "sansb", 9, "#6b5b34", track=0.9)


def scene_capitol(x, y, w, h):
    """US Capitol with a microchip and a gavel - the Nvidia hearing."""
    panel(x, y, w, h, "#dfe3e2")
    pen.rectangle([x, y + int(h * 0.74), x + w, y + h], fill="#c3c8c4")
    # capitol
    cx = x + int(w * 0.20)
    pen.rectangle([cx - 46, y + int(h * 0.42), cx + 46, y + int(h * 0.74)], fill="#f1efe6")
    pen.ellipse([cx - 26, y + int(h * 0.26), cx + 26, y + int(h * 0.50)], fill="#f1efe6")
    pen.line([cx, y + int(h * 0.16), cx, y + int(h * 0.26)], fill="#8b8b82", width=3)
    for i in range(5):
        pen.rectangle([cx - 42 + i * 18, y + int(h * 0.50), cx - 36 + i * 18, y + int(h * 0.74)], fill="#cfcdc2")
    # chip
    qx, qy = x + int(w * 0.60), y + int(h * 0.36)
    pen.rectangle([qx, qy, qx + 62, qy + 52], fill="#2b3a3a")
    pen.rectangle([qx + 10, qy + 10, qx + 52, qy + 42], fill="#3f5452")
    for i in range(4):
        pen.line([qx - 8, qy + 8 + i * 12, qx, qy + 8 + i * 12], fill="#8a9a94", width=2)
        pen.line([qx + 62, qy + 8 + i * 12, qx + 70, qy + 8 + i * 12], fill="#8a9a94", width=2)
    # gavel
    pen.line([x + int(w * 0.66), y + int(h * 0.78), x + int(w * 0.86), y + int(h * 0.60)], fill="#7a5c33", width=5)
    pen.polygon([(x + int(w * 0.80), y + int(h * 0.52)), (x + int(w * 0.92), y + int(h * 0.60)),
                 (x + int(w * 0.86), y + int(h * 0.68)), (x + int(w * 0.74), y + int(h * 0.60))], fill="#8d6b3d")
    text(x + 10, y + 8, "SENATE HEARING", "sansb", 9, "#4a5a58", track=0.9)


def scene_india(x, y, w, h):
    """Parliament's circular hall and a bigger chamber, 50% more seats."""
    panel(x, y, w, h, "#ece4d0")
    pen.rectangle([x, y + int(h * 0.76), x + w, y + h], fill="#d9cfb4")
    cx, cy = x + int(w * 0.30), y + int(h * 0.55)
    pen.ellipse([cx - 44, cy - 44, cx + 44, cy + 44], fill="#f3ecdb")
    pen.ellipse([cx - 40, cy - 40, cx + 40, cy + 40], outline="#b9ac8c", width=2)
    for i in range(16):
        rx = cx - 34 + (i % 8) * 9
        ry = cy - 18 + (i // 8) * 18
        pen.ellipse([rx, ry, rx + 6, ry + 6], fill="#8c7f62")
    pen.rectangle([cx - 3, y + int(h * 0.14), cx + 3, y + int(h * 0.26)], fill="#7a6f57")
    # seat grid, larger chamber
    for row in range(4):
        for col in range(6):
            sx = x + int(w * 0.56) + col * 15
            sy = y + int(h * 0.28) + row * 13
            pen.rectangle([sx, sy, sx + 9, sy + 8], fill="#a99a76")
    text(x + int(w * 0.54), y + int(h * 0.12), "+50% SEATS", "sansb", 12, "#6b6046", track=0.6)


def scene_elnino(x, y, w, h):
    """A warming globe under a hard sun, with a thermometer."""
    panel(x, y, w, h, "#e7dfc9")
    # sun
    sx, sy = x + w - 40, y + 34
    pen.ellipse([sx - 24, sy - 24, sx + 24, sy + 24], fill="#d99b33")
    for i in range(8):
        import math
        a = math.pi * 2 * i / 8
        pen.line([sx + int(30 * math.cos(a)), sy + int(30 * math.sin(a)),
                  sx + int(42 * math.cos(a)), sy + int(42 * math.sin(a))], fill="#d99b33", width=2)
    # globe
    gx, gy, gr = x + int(w * 0.38), y + int(h * 0.54), int(h * 0.30)
    pen.ellipse([gx - gr, gy - gr, gx + gr, gy + gr], fill="#3f6b7a")
    pen.ellipse([gx - gr + 6, gy - gr + 6, gx + gr - 6, gy + gr - 6], outline="#8fb2b6", width=1)
    pen.polygon([(gx - 26, gy - 18), (gx - 6, gy - 26), (gx + 6, gy - 6), (gx - 14, gy + 10)], fill="#7f9a63")
    pen.polygon([(gx + 4, gy + 12), (gx + 24, gy + 4), (gx + 30, gy + 24), (gx + 10, gy + 30)], fill="#7f9a63")
    for i in range(3):
        pen.arc([gx - gr + 10 + i * 8, gy - gr + 10, gx + gr - 10 - i * 8, gy + gr - 10], 200, 340, fill="#e8b567")
    # thermometer
    tx, ty = x + 14, y + 20
    pen.rounded_rectangle([tx, ty, tx + 10, ty + 74], radius=5, fill="#f4efe1")
    pen.rectangle([tx + 3, ty + 16, tx + 7, ty + 70], fill="#b8503a")
    pen.ellipse([tx - 5, ty + 62, tx + 15, ty + 82], fill="#b8503a")
    text(x + int(w * 0.50), y + int(h * 0.12), "STRONGEST ON RECORD", "sansb", 8.4, "#8a5a1f", track=0.7)


def scene_eu(x, y, w, h):
    """A ring of stars over a stalled budget chart."""
    panel(x, y, w, h, "#1f3a58")
    import math
    cx, cy = x + int(w * 0.30), y + int(h * 0.46)
    for i in range(12):
        a = math.pi * 2 * i / 12
        sx, sy = cx + int(46 * math.cos(a)), cy + int(46 * math.sin(a))
        _star(sx, sy, 4, "#e8c45c")
    # budget bars, one missing
    base = y + int(h * 0.86)
    for i, bh in enumerate((30, 44, 52, 38, 22)):
        bx = x + int(w * 0.56) + i * 18
        pen.rectangle([bx, base - bh, bx + 12, base], fill="#7f9bb5")
    pen.rectangle([x + int(w * 0.56) + 5 * 18, base - 6, x + int(w * 0.56) + 5 * 18 + 12, base], fill="#d1705c")
    pen.line([x + int(w * 0.56) - 4, base + 2, x + w - 8, base + 2], fill="#c9d6e2", width=1)


def scene_ebola(x, y, w, h):
    """A virus particle over a regional map."""
    panel(x, y, w, h, "#e7e3d6")
    # map blob
    pen.polygon([(x + 20, y + int(h * 0.52)), (x + 60, y + int(h * 0.36)), (x + 110, y + int(h * 0.40)),
                 (x + 150, y + int(h * 0.52)), (x + 130, y + int(h * 0.78)), (x + 70, y + int(h * 0.84)),
                 (x + 30, y + int(h * 0.72))], fill="#cfc7ae")
    for i, (dx, dy) in enumerate(((0.16, 0.44), (0.24, 0.56), (0.34, 0.50), (0.44, 0.60), (0.36, 0.70), (0.52, 0.52))):
        pen.ellipse([x + int(w * dx) - 4, y + int(h * dy) - 4, x + int(w * dx) + 4, y + int(h * dy) + 4],
                    fill="#b8503a" if i < 4 else "#8a8f6b")
    # virus
    vx, vy, vr = x + int(w * 0.74), y + int(h * 0.44), 26
    for i in range(10):
        import math
        a = math.pi * 2 * i / 10
        pen.line([vx + int(vr * 0.9 * math.cos(a)), vy + int(vr * 0.9 * math.sin(a)),
                  vx + int((vr + 10) * math.cos(a)), vy + int((vr + 10) * math.sin(a))], fill="#6d3a2f", width=2)
    pen.ellipse([vx - vr, vy - vr, vx + vr, vy + vr], fill="#8f4a39")
    pen.ellipse([vx - 12, vy - 8, vx + 4, vy + 8], fill="#c98b6d")
    text(x + 10, y + 8, "EBOLA RISK", "sansb", 9, "#7a3c2b", track=0.9)


def scene_jets(x, y, w, h):
    """Two fighters over water, a radar arc - the China-Japan patrol row."""
    panel(x, y, w, h, "#cdd9dc")
    pen.rectangle([x, y + int(h * 0.66), x + w, y + h], fill="#3b6a7c")
    for i in range(4):
        pen.line([x + 8, y + int(h * 0.72) + i * 9, x + w - 8, y + int(h * 0.72) + i * 9], fill="#517f8f")
    # jets
    for jx, jy, s in ((x + int(w * 0.20), y + int(h * 0.26), 1), (x + int(w * 0.58), y + int(h * 0.38), 1)):
        pen.polygon([(jx, jy), (jx + 36, jy + 10), (jx + 36, jy + 16), (jx + 4, jy + 22)], fill="#33424b")
        pen.polygon([(jx + 12, jy + 8), (jx + 2, jy - 8), (jx + 8, jy + 6)], fill="#33424b")
        pen.polygon([(jx + 14, jy + 18), (jx + 8, jy + 34), (jx + 20, jy + 20)], fill="#33424b")
    # radar
    rx, ry = x + w - 44, y + int(h * 0.60)
    for r in (16, 28, 40):
        pen.arc([rx - r, ry - r, rx + r, ry + r], 180, 360, fill="#7f9aa0")
    pen.line([rx, ry, rx, ry - 40], fill="#7f9aa0", width=1)
    text(x + 10, y + 8, "AIR PATROLS", "sansb", 9, "#2d4b57", track=0.9)


def _star(cx, cy, r, fill):
    import math
    pts = []
    for i in range(10):
        a = -math.pi / 2 + math.pi * i / 5
        rad = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rad * math.cos(a), cy + rad * math.sin(a)))
    pen.polygon(pts, fill=fill)


def _mix(a, b, t):
    a = tuple(int(a[i:i + 2], 16) for i in (1, 3, 5))
    b = tuple(int(b[i:i + 2], 16) for i in (1, 3, 5))
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


# ---------------------------------------------------------------- content ---

LEADS = [
    {
        "scene": scene_hormuz,
        "kick": "MIDDLE EAST  ·  ENERGY  ·  WAR",
        "head": "Iran hits ships in Hormuz; US turns back 163 vessels",
        "deck": "Fighting at the strait is the heaviest since summer. Tehran threatens Gulf energy sites; "
                "traders weigh the attacks against rising supply, and oil slips.",
    },
    {
        "scene": scene_kyiv,
        "kick": "UKRAINE  ·  WAR  ·  DIPLOMACY",
        "head": "Kyiv mourns after a third day of Russian strikes",
        "deck": "Mourning in the capital after drones and missiles hit a shopping centre in Obolon; "
                "crews are still clearing debris.",
    },
    {
        "scene": scene_bitcoin,
        "kick": "MARKETS  ·  TECHNOLOGY",
        "head": "Bitcoin at a two-year low on a quantum warning",
        "deck": "$190bn left crypto and $2.2bn of positions were liquidated after US agencies urged a "
                "faster shift to post-quantum cryptography.",
    },
]

CARDS = [
    (scene_gaza, "PALESTINE",
     "Rain floods Gaza's camps as the UN pleads for access",
     "1.4m displaced; a 500-strong UN force is due within two months."),
    (scene_knesset, "ISRAEL",
     "Eisenkot has until Sunday to present a coalition",
     "The ex-general is set to replace Netanyahu; Orthodox enlistment is the sticking point."),
    (scene_capitol, "UNITED STATES",
     "Huang grilled in the Senate over chips sent to China",
     "Nvidia's chief admitted diversions; the Justice Department has subpoenaed the firm."),
    (scene_india, "INDIA",
     "Parliament votes to enlarge the Lok Sabha by half",
     "The 132nd amendment also reserves a third of the seats for women."),
    (scene_elnino, "CLIMATE",
     "The strongest El Nino on record peaks this month",
     "The WMO says it runs into 2027; 2026 is among the hottest years measured."),
    (scene_eu, "EUROPEAN UNION",
     "EU leaders fail to bridge the 2028-34 budget",
     "Talks stalled in Brussels; ministers agreed tighter visa screening for Russians."),
    (scene_ebola, "DR CONGO  ·  HEALTH",
     "Ebola outbreak could reach 11 countries, models warn",
     "Nature Health puts fragile neighbours such as Burundi most at risk."),
    (scene_jets, "CHINA  ·  JAPAN",
     "Beijing cites 'provocations' for its air patrols",
     "Tokyo says it will stay alert as the row over the islands sharpens."),
]

BRIEFS = [
    ("RUSSIA", "Moscow summons British and French envoys over a call transcript Paris calls fake."),
    ("GERMANY", "Berlin backs EU rules for failing clearing houses; Brussels sues Meta over scams."),
    ("UNITED KINGDOM", "Amber rain warning for South Wales; peers debate the Troubles bill."),
    ("FRANCE", "UEFA orders Marseille behind closed doors after fan violence."),
    ("VATICAN", "Watchdog logs 24,000 abuse complaints from religious orders in 2025."),
    ("SWITZERLAND", "Police seek help naming a climber frozen in a glacier for 70 years."),
    ("FINLAND", "Youth unemployment hits 24.4%, among Europe's highest."),
    ("CANADA", "Carney concedes Canada will miss its emissions target."),
    ("WASHINGTON", "Trump and Jeffries talk as a shutdown looms after the midterms."),
    ("MEXICO", "An El Nino storm floods Tijuana, closing streets under mud."),
    ("GUATEMALA", "Two royal Maya tombs, AD 300 to 400, found at La Honradez."),
    ("HAITI", "State university hospital reopens, two years after gangs shut it."),
    ("ARGENTINA", "Money-laundering inquiry opened into the referees' chief."),
    ("NIGERIA", "NLC and JOHESU strike deadline expires today over the N70,000 allowance."),
    ("SOUTH AFRICA", "Ramaphosa orders the state airline SAA into business rescue."),
    ("HORN OF AFRICA", "UN: famine warnings flash red in Somalia, South Sudan and Sudan."),
    ("EGYPT", "Cairo denies a part in Ethiopia's talks on commercial port access."),
    ("YEMEN", "Houthi missile debris injures four in Riyadh; four attacks claimed."),
    ("JORDAN", "Two US soldiers die in a vehicle accident, the Army says."),
    ("INDONESIA", "The New Asia Forum opens in Bali as friendly leaders arrive."),
    ("PHILIPPINES", "Duterte testifies in her impeachment trial; peso breaches 64."),
    ("SOUTH KOREA", "Seoul and Tokyo extend a $10bn currency swap for three years."),
    ("AUSTRALIA", "La Caisse agrees to buy Edify Energy for $723m."),
    ("MALAYSIA", "Police widen the SPM exam-leak inquiry and move case files online."),
    ("CHINA", "Beijing clamps down on vulgar micro-dramas, a booming genre."),
    ("PENTAGON", "Trump denies a report that he plans to dismiss Hegseth."),
    ("TEXAS", "A firing-squad execution of Nidal Hasan is set for Saturday."),
    ("SPACE", "A reported SpaceX-Tesla merger faces shareholder and regulatory hurdles."),
    ("GOLF", "Woods returns after 867 days and shoots 77 at the Hero World Challenge."),
    ("FOOTBALL", "Haaland reaches another milestone as Manchester City beat Leeds 2-0."),
]

SOURCES = ("Items reported on 4 December 2026 by Reuters, AP, AFP, BBC, The Guardian, Bloomberg, CNBC, "
           "Al Jazeera, Xinhua, Yonhap, Anadolu, The Straits Times, Taipei Times, The Manila Times, "
           "Nature Health, the WMO and the UN. Drawn by this entry's own code.")

# ------------------------------------------------------------------ page ----

REGION_OF = {
    "RUSSIA": "EUROPE", "UKRAINE": "EUROPE", "GERMANY": "EUROPE", "UNITED KINGDOM": "EUROPE",
    "FRANCE": "EUROPE", "VATICAN": "EUROPE", "SWITZERLAND": "EUROPE", "FINLAND": "EUROPE",
    "EUROPEAN UNION": "EUROPE", "PALESTINE": "MIDDLE EAST", "ISRAEL": "MIDDLE EAST",
    "EGYPT": "MIDDLE EAST", "YEMEN": "MIDDLE EAST", "JORDAN": "MIDDLE EAST",
    "NIGERIA": "AFRICA", "SOUTH AFRICA": "AFRICA", "HORN OF AFRICA": "AFRICA",
    "DR CONGO": "AFRICA", "DR CONGO - HEALTH": "AFRICA", "INDIA": "ASIA", "INDONESIA": "ASIA", "PHILIPPINES": "ASIA",
    "SOUTH KOREA": "ASIA", "MALAYSIA": "ASIA", "CHINA": "ASIA", "CHINA - JAPAN": "ASIA",
    "UNITED STATES": "AMERICAS", "WASHINGTON": "AMERICAS", "PENTAGON": "AMERICAS",
    "TEXAS": "AMERICAS", "CANADA": "AMERICAS", "MEXICO": "AMERICAS", "GUATEMALA": "AMERICAS",
    "HAITI": "AMERICAS", "ARGENTINA": "AMERICAS", "AUSTRALIA": "OCEANIA",
    "CLIMATE": "GLOBAL", "SPACE": "GLOBAL", "GOLF": "GLOBAL", "FOOTBALL": "GLOBAL",
    "MIDDLE EAST - ENERGY - WAR": "MIDDLE EAST", "UKRAINE - WAR - DIPLOMACY": "EUROPE",
    "MARKETS - TECHNOLOGY": "GLOBAL",
}
_ORDER = ["EUROPE", "MIDDLE EAST", "AFRICA", "ASIA", "AMERICAS", "OCEANIA", "GLOBAL"]


def _region(tag: str) -> str:
    return REGION_OF[" - ".join(p.strip() for p in tag.replace("·", "-").split("-") if p.strip())]


_tally: dict[str, int] = {}
for _tag in [c[1] for c in CARDS] + [b[0] for b in BRIEFS] + [l["kick"] for l in LEADS]:
    _tally[_region(_tag)] = _tally.get(_region(_tag), 0) + 1


M = 24
CW = SIDE - 2 * M

_REGIONS = [r for r in _ORDER if _tally.get(r)]
SOURCES_LIST = ("Reuters", "AP", "AFP", "BBC", "The Guardian", "Bloomberg", "CNBC",
                "Al Jazeera", "Xinhua", "Yonhap", "Anadolu", "The Straits Times",
                "Taipei Times", "The Manila Times", "Nature Health", "the WMO", "the UN")

# Masthead: a solid band, then the day at display size. One dominant element.
pen.rectangle([0, 0, SIDE, 27], fill=INK)
text(M, 9, "THE WORLD IN ONE PAGE", "sansb", 10.5, PAPER, track=2.6)
text(SIDE - M, 10, "FINAL EDITION  ·  COMPILED 06:00 UTC", "sansb", 8.4, PAPER,
     anchor="ra", track=1.6)

text(M, 36, "Friday 4 December 2026", "serifb", 56, INK)

# The paper states its size before the reader starts reading.
_stories = len(LEADS) + len(CARDS) + len(BRIEFS)
_dates = len({c[1] for c in CARDS} | {b[0] for b in BRIEFS})
stack_x = SIDE - M
text(stack_x, 40, "NUMBERED", "sansb", 22, RED, anchor="ra", track=0.6)
text(stack_x, 68, f"1 TO {_stories}  ·  {len(_REGIONS)} REGIONS  ·  {_dates} DATELINES",
     "sans", 9, GREY, anchor="ra", track=0.9)

rule(M, 104, SIDE - M, INK, 1)
rule(M, 108, SIDE - M, INK, 3)
census = (f"{_stories} STORIES  ·  {_dates} DATELINES  ·  "
          + "  ·  ".join(f"{r} {_tally[r]}" for r in _ORDER if _tally.get(r))
          + "  ·  NUMBERED 1 TO " + str(_stories))
text(M, 116, census, "sans", 9.2, BODY, track=0.5)

# Leads: one hero, two secondary. The page needs a first landing point.
hero_w = int(CW * 0.62)
side_x = M + hero_w + 20
side_w = SIDE - M - side_x
lead_y = 136

hero = LEADS[0]
scene_at(hero["scene"], M, lead_y, hero_w, 178)
text(M, lead_y + 186, f"01  " + hero["kick"], "sansb", 8.4, RED, track=0.9)
hrows = wrap(hero["head"], "serifb", 31, hero_w)
if len(hrows) > 2:
    raise SystemExit("hero headline too long: " + hero["head"])
hy = lines(M, lead_y + 200, hrows, "serifb", 31, INK, lead=34)
drows = wrap(hero["deck"], "sans", 11.4, hero_w)
if len(drows) > 2:
    raise SystemExit("hero deck too long: " + hero["deck"])
lines(M, hy + 4, drows, "sans", 11.4, BODY, lead=13.4)

for n, lead in enumerate(LEADS[1:], start=2):
    ly = lead_y + (n - 2) * 152
    scene_at(lead["scene"], side_x, ly, side_w, 70)
    text(side_x, ly + 78, f"{n:02d}  " + lead["kick"], "sansb", 7.4, RED, track=0.8)
    srows = wrap(lead["head"], "serifb", 15, side_w)
    if len(srows) > 3:
        raise SystemExit("secondary headline too long: " + lead["head"])
    sy = lines(side_x, ly + 88, srows, "serifb", 15, INK, lead=16.4)
    ddrows = wrap(lead["deck"], "sans", 9.6, side_w)
    if len(ddrows) > 2:
        raise SystemExit("secondary deck too long: " + lead["deck"])
    lines(side_x, sy + 2, ddrows, "sans", 9.6, BODY, lead=11.0)

# Section: pictures
rule(M, 440, SIDE - M, INK, 1)
text(M, 446, "THE DAY IN PICTURES", "sansb", 9.5, INK, track=2.0)
text(SIDE - M, 446, "STORIES 04 TO 11", "sans", 8.2, GREY, anchor="ra", track=0.9)

card_w = (CW - 3 * 14) // 4
card_h_img = 72
row1, row2 = 458, 604
for idx, (scene, place, head, deck) in enumerate(CARDS):
    col = idx % 4
    row = idx // 4
    cx = M + col * (card_w + 14)
    cy = row1 if row == 0 else row2
    scene_at(scene, cx, cy, card_w, card_h_img)
    text(cx, cy + card_h_img + 4, f"{idx + 4:02d}  {place}", "sansb", 7.6, RED, track=0.7)
    hrows = wrap(head, "serifb", 16, card_w)
    if len(hrows) > 2:
        raise SystemExit("card headline too long: " + head)
    yy = lines(cx, cy + card_h_img + 15, hrows, "serifb", 16, INK, lead=17.4)
    yy = cy + card_h_img + 15 + 2 * 17.4
    drows = wrap(deck, "sans", 10.4, card_w)
    if len(drows) > 2:
        raise SystemExit("card deck too long: " + deck)
    lines(cx, yy + 2, drows, "sans", 10.4, BODY, lead=11.8)


# Section: briefs, one numbered line each
def brief(x, y, w, place, body, number):
    f_tag = face("sansb", 8.8)
    f_txt = face("sans", 10.6)
    tag = f"{number:02d}  " + place
    tag_w = pen.textlength(tag + "   ", font=f_tag)
    if pen.textlength(body, font=f_txt) > w - tag_w:
        raise SystemExit(f"brief runs past one line: {place} {body}")
    text(x, y, tag, "sansb", 8.8, RED, track=0.5)
    text(x + tag_w, y - 0.6, body, "sans", 10.6, INK)


rule(M, 748, SIDE - M, INK, 1)
text(M, 754, "THE WORLD IN BRIEF", "sansb", 9.5, INK, track=2.0)
text(SIDE - M, 754, "STORIES 12 TO 41, ONE LINE EACH", "sans", 8.2, GREY, anchor="ra", track=0.9)

per_col = 15
col_w = (CW - 26) // 2
top = 770
for idx, (place, body) in enumerate(BRIEFS):
    col = idx // per_col
    row = idx % per_col
    bx = M + col * (col_w + 26)
    by = top + row * 14.6
    if idx and idx % per_col == 0:
        pen.line([bx - 13, top - 6, bx - 13, top + per_col * 14.6 - 10], fill=RULE, width=1)
    brief(bx, by, col_w, place, body, number=idx + 12)

# Footer
rule(M, 992, SIDE - M, RULE, 1)
text(M, 995, SOURCES, "sans", 7.2, GREY, track=0.1)

# Audit: nothing may run off the paper or be cut short.
overflow = [t for t in TRACKED if t[2] > SIDE - 4 or t[3] > SIDE - 2 or t[0] < 2]
for t in overflow[:10]:
    print("OVERFLOW", t)
if overflow:
    raise SystemExit(f"{len(overflow)} text boxes run off the page")

canvas.save(OUT, "PNG", optimize=True)
print(f"wrote {OUT} {canvas.size[0]}x{canvas.size[1]} {OUT.stat().st_size} bytes")
