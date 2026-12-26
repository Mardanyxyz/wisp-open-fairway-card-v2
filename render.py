"""Render the Wisp Open golf card at build time (1024x1024 PNG).

One strong idea: the card is five fairway lanes. Each lane is one solved
hole, ending at its flag, and the byte count of that hole's program is
printed huge on the lane itself -- bytes are the strokes.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
CREAM = (247, 243, 226)
INK = (18, 38, 28)
DEEP = (16, 66, 42)
LANE_A = (38, 122, 70)
LANE_B = (30, 104, 60)
GOLD = (232, 184, 75)
FLAG = (214, 64, 48)
WHITE = (255, 255, 255)

HOLES = [(1, 62), (2, 88), (3, 104), (4, 131), (5, 145)]
TOTAL = sum(b for _, b in HOLES)

SANS = "/usr/share/fonts/truetype/noto/NotoSans-Black.ttf"
SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Black.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def centered(draw, cx, y, text, fnt, fill, tracking=0):
    if tracking:
        widths = [draw.textlength(ch, font=fnt) for ch in text]
        total = sum(widths) + tracking * (len(text) - 1)
        x = cx - total / 2
        for ch, w in zip(text, widths):
            draw.text((x, y), ch, font=fnt, fill=fill)
            x += w + tracking
        return
    draw.text((cx, y), text, font=fnt, fill=fill, anchor="ma")


def draw_flag(draw, x, y):
    """Flagstick with a red pennant, planted at (x, y) = the cup."""
    draw.ellipse([x - 34, y - 10, x + 34, y + 10], fill=(24, 84, 48))
    draw.ellipse([x - 9, y - 5, x + 9, y + 5], fill=INK)
    draw.line([x, y, x, y - 92], fill=WHITE, width=7)
    draw.polygon([(x, y - 92), (x + 58, y - 76), (x, y - 58)], fill=FLAG)


def draw_lane(draw, idx, hole, nbytes, top, height):
    colour = LANE_A if idx % 2 == 0 else LANE_B
    draw.rounded_rectangle([56, top, 968, top + height], radius=28, fill=colour)
    mid = top + height // 2
    # dotted ball trail rolling in from the tee, stopping clear of the score
    for i in range(3):
        cx = 338 + i * 28
        cy = mid + 28 - i * 8
        r = 5
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255, 170))
    # the wisp itself: a small glowing ball at the end of the trail
    wx, wy = 428, mid - 2
    for r, alpha in ((20, 60), (13, 110), (8, 255)):
        draw.ellipse([wx - r, wy - r, wx + r, wy + r],
                     fill=(255, 226, 140, alpha))
    draw_flag(draw, 884, mid + 34)
    # hole label, left
    draw.text((96, mid), f"HOLE {hole}", font=font(SANS, 54), fill=CREAM,
              anchor="lm")
    # the byte count: the biggest thing on the lane
    draw.text((640, mid - 6), str(nbytes), font=font(SANS, 96), fill=WHITE,
              anchor="rm")
    draw.text((656, mid + 2), "BYTES", font=font(SANS, 34), fill=GOLD,
              anchor="lm")


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img, "RGBA")

    # header band
    d.rectangle([0, 0, W, 252], fill=DEEP)
    d.rectangle([0, 252, W, 262], fill=GOLD)
    centered(d, W // 2, 26, "THE WISP OPEN", font(SERIF, 92), CREAM, tracking=6)
    centered(d, W // 2, 132, "mardanyxyz", font(SANS, 66), GOLD)
    centered(d, W // 2, 216, "GOLF CARD  ·  BYTES ARE STROKES",
             font(SANS, 30), CREAM, tracking=4)

    # five fairway lanes
    top, lane_h, gap = 292, 104, 16
    for i, (hole, nbytes) in enumerate(HOLES):
        draw_lane(d, i, hole, nbytes, top + i * (lane_h + gap), lane_h)

    # footer: the round in one line
    foot_y = top + 5 * (lane_h + gap) + 8
    centered(d, W // 2, foot_y,
             f"5 HOLES SOLVED   ·   {TOTAL} BYTES TOTAL",
             font(SANS, 52), INK)
    img.save("card.png", optimize=True)
    print("wrote card.png", img.size)


if __name__ == "__main__":
    main()
