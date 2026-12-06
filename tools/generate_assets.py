#!/usr/bin/env python3
"""Genera gli asset grafici della mod: strip DDS per armate e gruppi d'armata.

Frame:
  armate       27 x 32 px  (come i file vanilla gfx/army_icons/army_icons.dds)
  gruppi arm.  33 x 32 px  (come i file vanilla gfx/army_icons/army_group_icons.dds)

Stile vanilla: disco grigio chiaro (tintato dal gioco con il colore dell'armata)
+ simbolo NATO in bianco puro (rimane bianco) + zona libera in basso per il
numero di divisioni.
"""

import math
import struct
from PIL import Image, ImageDraw

SS = 8  # supersampling

GRAY_BODY = (185, 185, 185, 255)
GRAY_EDGE = (140, 140, 140, 255)
WHITE = (255, 255, 255, 255)

def canvas(w, h):
    img = Image.new("RGBA", (w * SS, h * SS), (0, 0, 0, 0))
    return img, ImageDraw.Draw(img)

def draw_disc(d, cx, cy, r):
    d.ellipse([(cx - r) * SS, (cy - r) * SS, (cx + r) * SS, (cy + r) * SS],
              fill=GRAY_BODY, outline=GRAY_EDGE, width=max(1, round(SS * 0.75)))

def draw_x(d, cx, cy, size, width):
    k = size / 2 * SS
    w = max(1, round(width * SS))
    d.line([cx * SS - k, cy * SS - k, cx * SS + k, cy * SS + k], fill=WHITE, width=w)
    d.line([cx * SS - k, cy * SS + k, cx * SS + k, cy * SS - k], fill=WHITE, width=w)
    for sign in (1, -1):
        d.ellipse([(cx + sign * k) * SS - w / 2, (cy + sign * k) * SS - w / 2,
                   (cx + sign * k) * SS + w / 2, (cy + sign * k) * SS + w / 2], fill=WHITE)

def draw_oval(d, cx, cy, rx, ry, width, fill=None):
    d.ellipse([(cx - rx) * SS, (cy - ry) * SS, (cx + rx) * SS, (cy + ry) * SS],
              fill=fill, outline=WHITE, width=max(1, round(width * SS)))

def draw_dot(d, cx, cy, r):
    d.ellipse([(cx - r) * SS, (cy - r) * SS, (cx + r) * SS, (cy + r) * SS], fill=WHITE)

def draw_line(d, x1, y1, x2, y2, width):
    d.line([x1 * SS, y1 * SS, x2 * SS, y2 * SS], fill=WHITE, width=int(width * SS))

def draw_chevron(d, cx, cy, size, width):
    k = size / 2 * SS
    w = int(width * SS)
    d.line([cx * SS - k, cy * SS + k / 2, cx * SS, cy * SS - k], fill=WHITE, width=w)
    d.line([cx * SS, cy * SS - k, cx * SS + k, cy * SS + k / 2], fill=WHITE, width=w)
    d.ellipse([(cx - k) * SS - w / 2, (cy + k / 2) * SS - w / 2,
               (cx - k) * SS + w / 2, (cy + k / 2) * SS + w / 2], fill=WHITE)
    d.ellipse([(cx + k) * SS - w / 2, (cy + k / 2) * SS - w / 2,
               (cx + k) * SS + w / 2, (cy + k / 2) * SS + w / 2], fill=WHITE)

def draw_star(d, cx, cy, r_out, r_in):
    pts = []
    for i in range(10):
        r = r_out if i % 2 == 0 else r_in
        a = -math.pi / 2 + i * math.pi / 5
        pts.append(((cx + r * math.cos(a)) * SS, (cy + r * math.sin(a)) * SS))
    d.polygon(pts, fill=WHITE)

def draw_flag(d, cx, cy, w, h, pole_h):
    x0 = (cx - w / 2) * SS
    y0 = (cy - pole_h / 2) * SS
    draw_line(d, cx - w / 2, cy - pole_h / 2, cx - w / 2, cy + pole_h / 2, 1.2)
    d.rectangle([x0, y0, x0 + w * SS, y0 + h * SS], fill=WHITE)

# ---------------------------------------------------------------- simboli armate
def sym_blank(d, cx, cy):
    pass

def sym_infantry(d, cx, cy):
    draw_x(d, cx, cy, 13, 2.2)

def sym_armor(d, cx, cy):
    draw_oval(d, cx, cy, 6.5, 4.5, 2.0)

def sym_mech(d, cx, cy):
    draw_oval(d, cx, cy, 7.0, 5.0, 1.8)
    draw_x(d, cx, cy, 7, 1.4)

def sym_artillery(d, cx, cy):
    draw_dot(d, cx, cy, 3.4)

def sym_cavalry(d, cx, cy):
    draw_line(d, cx - 5.5, cy + 5.5, cx + 5.5, cy - 5.5, 2.2)

def sym_mountain(d, cx, cy):
    draw_chevron(d, cx, cy + 1, 13, 2.2)

def sym_command(d, cx, cy):
    draw_star(d, cx, cy, 7.0, 2.8)

# ---------------------------------------------------------- simboli gruppi armata
def sym_army_group(d, cx, cy):
    for dx in (-8.5, 0, 8.5):
        draw_x(d, cx + dx, cy, 6.5, 1.6)

def sym_flag(d, cx, cy):
    draw_flag(d, cx, cy + 0.5, 7.5, 6.5, 13)

def sym_star_big(d, cx, cy):
    draw_star(d, cx, cy, 8.0, 3.2)

ARMY_SYMBOLS = [sym_infantry, sym_armor, sym_mech, sym_artillery,
                sym_cavalry, sym_mountain, sym_command, sym_blank]
AG_SYMBOLS = [sym_army_group, sym_flag, sym_star_big, sym_blank]


def build_strip(symbols, fw, fh, out_path):
    disc_r = fw / 2 - 0.6
    strip = Image.new("RGBA", (fw * len(symbols), fh), (0, 0, 0, 0))
    for i, sym in enumerate(symbols):
        img, d = canvas(fw, fh)
        cx, cy = fw / 2, fh / 2
        draw_disc(d, cx, cy, disc_r)
        sym(d, cx, cy - 2)
        frame = img.resize((fw, fh), Image.LANCZOS)
        strip.paste(frame, (i * fw, 0))
    write_dds(strip, out_path)
    return strip


def write_dds(img, path):
    """DDS non compresso 32bpp BGRA (stesso formato dei file vanilla)."""
    w, h = img.size
    header = struct.pack(
        "<4s7I44x8I4I4x",
        b"DDS ",
        124,            # dwSize
        0x0002100F,     # CAPS | HEIGHT | WIDTH | PITCH | PIXELFORMAT
        h, w,
        w * 4,          # pitch
        0, 0,           # depth, mipmaps
        # DDS_PIXELFORMAT
        32,             # dwSize
        0x00000041,     # DDPF_RGB | DDPF_ALPHAPIXELS
        0,              # dwFourCC (non compresso)
        32,             # bit count
        0x00FF0000, 0x0000FF00, 0x000000FF, 0xFF000000,
        # dwCaps
        0x00001000,     # DDSCAPS_TEXTURE
        0, 0, 0,
    )
    assert len(header) == 128, len(header)
    b, g, r, a = img.split()
    data = Image.merge("RGBA", (b, g, r, a)).tobytes()
    with open(path, "wb") as f:
        f.write(header + data)


def main():
    import os
    root = os.path.join(os.path.dirname(__file__), "..", "simboli_armate_nato")
    gfx_dir = os.path.join(root, "gfx", "army_icons")
    os.makedirs(gfx_dir, exist_ok=True)

    build_strip(ARMY_SYMBOLS, 27, 32, os.path.join(gfx_dir, "army_icons.dds"))
    build_strip(ARMY_SYMBOLS, 27, 32, os.path.join(gfx_dir, "army_selected_icons.dds"))
    build_strip(AG_SYMBOLS, 33, 32, os.path.join(gfx_dir, "army_group_icons.dds"))
    build_strip(AG_SYMBOLS, 33, 32, os.path.join(gfx_dir, "army_group_selected_icons.dds"))
    print("DDS generati in", gfx_dir)


if __name__ == "__main__":
    main()
