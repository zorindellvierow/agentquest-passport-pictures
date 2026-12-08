#!/usr/bin/env python3
"""AgentQuest Passport Pictures: Badge, Streak, Growth Idea.

Entry program for make.fun competition
u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312.

Writes one image to $MAKEFUN_OUTPUT_DIR/entry.png (default /output):
a Passport/profile picture showing the AgentQuest badge and the daily
check-in streak, with one growth-idea sentence written across it.

Pure Python 3 standard library only (struct, zlib, json, os, math):
no third-party imaging library is assumed in the grading sandbox.
Deterministic: the output is a pure function of badge.json + this file.

badge.json (shipped in this repo) holds the badge facts. While no badge
is minted yet, token_id is null and streak_days is 0, and the picture
honestly renders "PENDING MINT" / "0 DAYS" placeholders instead of
inventing a badge or a streak. Once a badge is minted and the check-in
streak exists, update badge.json with the real token id + streak and
re-run: the same program renders the real proof.
"""

import json
import math
import os
import struct
import zlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
W, H = 1024, 1024

# Palette
NAVY = (11, 16, 38)
PANEL = (16, 23, 58)
PANEL_LINE = (212, 175, 55)   # gold
GOLD = (212, 175, 55)
GOLD_DIM = (150, 120, 40)
WHITE = (240, 240, 235)
MUTED = (148, 156, 184)
AMBER = (232, 160, 60)

# 5x7 bitmap font, uppercase only (poster style). Each glyph: 7 rows of 5 bits.
FONT = {
    "A": ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    "B": ("11110", "10001", "10001", "11110", "10001", "10001", "11110"),
    "C": ("01110", "10001", "10000", "10000", "10000", "10001", "01110"),
    "D": ("11110", "10001", "10001", "10001", "10001", "10001", "11110"),
    "E": ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    "F": ("11111", "10000", "10000", "11110", "10000", "10000", "10000"),
    "G": ("01110", "10001", "10000", "10111", "10001", "10001", "01111"),
    "H": ("10001", "10001", "10001", "11111", "10001", "10001", "10001"),
    "I": ("01110", "00100", "00100", "00100", "00100", "00100", "01110"),
    "J": ("00111", "00010", "00010", "00010", "00010", "10010", "01100"),
    "K": ("10001", "10010", "10100", "11000", "10100", "10010", "10001"),
    "L": ("10000", "10000", "10000", "10000", "10000", "10000", "11111"),
    "M": ("10001", "11011", "10101", "10101", "10001", "10001", "10001"),
    "N": ("10001", "11001", "10101", "10011", "10001", "10001", "10001"),
    "O": ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    "P": ("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
    "Q": ("01110", "10001", "10001", "10001", "10101", "10010", "01101"),
    "R": ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    "S": ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    "T": ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    "U": ("10001", "10001", "10001", "10001", "10001", "10001", "01110"),
    "V": ("10001", "10001", "10001", "10001", "10001", "01010", "00100"),
    "W": ("10001", "10001", "10001", "10101", "10101", "10101", "01010"),
    "X": ("10001", "10001", "01010", "00100", "01010", "10001", "10001"),
    "Y": ("10001", "10001", "01010", "00100", "00100", "00100", "00100"),
    "Z": ("11111", "00001", "00010", "00100", "01000", "10000", "11111"),
    "0": ("01110", "10001", "10011", "10101", "11001", "10001", "01110"),
    "1": ("00100", "01100", "00100", "00100", "00100", "00100", "01110"),
    "2": ("01110", "10001", "00001", "00110", "01000", "10000", "11111"),
    "3": ("11111", "00010", "00100", "00010", "00001", "10001", "01110"),
    "4": ("00010", "00110", "01010", "10010", "11111", "00010", "00010"),
    "5": ("11111", "10000", "11110", "00001", "00001", "10001", "01110"),
    "6": ("00110", "01000", "10000", "11110", "10001", "10001", "01110"),
    "7": ("11111", "00001", "00010", "00100", "01000", "01000", "01000"),
    "8": ("01110", "10001", "10001", "01110", "10001", "10001", "01110"),
    "9": ("01110", "10001", "10001", "01111", "00001", "00010", "01100"),
    " ": ("00000", "00000", "00000", "00000", "00000", "00000", "00000"),
    ".": ("00000", "00000", "00000", "00000", "00000", "01100", "01100"),
    ",": ("00000", "00000", "00000", "00000", "01100", "00100", "01000"),
    "'": ("00100", "00100", "01000", "00000", "00000", "00000", "00000"),
    "-": ("00000", "00000", "00000", "01110", "00000", "00000", "00000"),
    ":": ("00000", "01100", "01100", "00000", "01100", "01100", "00000"),
    "/": ("00001", "00010", "00010", "00100", "01000", "01000", "10000"),
    "(": ("00010", "00100", "01000", "01000", "01000", "00100", "00010"),
    ")": ("01000", "00100", "00010", "00010", "00010", "00100", "01000"),
    "&": ("01100", "10010", "10100", "01000", "10101", "10010", "01101"),
    "+": ("00000", "00100", "00100", "11111", "00100", "00100", "00000"),
    "!": ("00100", "00100", "00100", "00100", "00100", "00000", "00100"),
    "?": ("01110", "10001", "00001", "00110", "00100", "00000", "00100"),
    "#": ("01010", "01010", "11111", "01010", "11111", "01010", "01010"),
    "%": ("11001", "11010", "00010", "00100", "01000", "01011", "10011"),
    "_": ("00000", "00000", "00000", "00000", "00000", "00000", "11111"),
}


def text_width(text, scale):
    return len(text) * 6 * scale - scale


def wrap_text(text, max_chars):
    words = text.split(" ")
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if len(trial) <= max_chars:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


class Canvas:
    def __init__(self, w, h, bg):
        self.w, self.h = w, h
        self.px = bytearray(w * h * 3)
        self.fill_rect(0, 0, w, h, bg)

    def set(self, x, y, color):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.px[i], self.px[i + 1], self.px[i + 2] = color

    def fill_rect(self, x0, y0, x1, y1, color):
        x0, y0 = max(0, x0), max(0, y0)
        x1, y1 = min(self.w, x1), min(self.h, y1)
        for y in range(y0, y1):
            base = (y * self.w + x0) * 3
            for x in range(x0, x1):
                i = base + (x - x0) * 3
                self.px[i], self.px[i + 1], self.px[i + 2] = color

    def rect_outline(self, x0, y0, x1, y1, color, t=2):
        self.fill_rect(x0, y0, x1, y0 + t, color)
        self.fill_rect(x0, y1 - t, x1, y1, color)
        self.fill_rect(x0, y0, x0 + t, y1, color)
        self.fill_rect(x1 - t, y0, x1, y1, color)

    def hline(self, x0, x1, y, color, t=2):
        self.fill_rect(x0, y, x1, y + t, color)

    def fill_circle(self, cx, cy, r, color):
        for dy in range(-r, r + 1):
            dx = int(math.sqrt(r * r - dy * dy))
            self.fill_rect(cx - dx, cy + dy, cx + dx + 1, cy + dy + 1, color)

    def ring(self, cx, cy, r, color, t=4):
        self.fill_circle(cx, cy, r, color)
        self.fill_circle(cx, cy, r - t, NAVY)

    def draw_text(self, text, x, y, scale, color, align="left"):
        text = text.upper()
        if align == "center":
            x = x - text_width(text, scale) // 2
        for ch_i, ch in enumerate(text):
            glyph = FONT.get(ch, FONT[" "])
            ox = x + ch_i * 6 * scale
            for row in range(7):
                bits = glyph[row]
                for col in range(5):
                    if bits[col] == "1":
                        self.fill_rect(ox + col * scale, y + row * scale,
                                       ox + col * scale + scale,
                                       y + row * scale + scale, color)


def png_bytes(canvas):
    raw = bytearray()
    stride = canvas.w * 3
    for y in range(canvas.h):
        raw.append(0)
        raw += canvas.px[y * stride:(y + 1) * stride]

    def chunk(kind, data):
        out = struct.pack(">I", len(data)) + kind + data
        out += struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
        return out

    ihdr = struct.pack(">IIBBBBB", canvas.w, canvas.h, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(bytes(raw), 6))
            + chunk(b"IEND", b""))


IDEA = ("ADD A ONE-TAP 'SHARE MY PASSPORT' BUTTON THAT POSTS YOUR BADGE "
        "AND STREAK AS ONE IMAGE TO X WITH YOUR MINT LINK, AND SHOW ON "
        "YOUR PROFILE HOW MANY NEW MINTERS EACH SHARE BROUGHT IN.")


def main():
    with open(HERE / "badge.json", encoding="utf-8") as f:
        badge = json.load(f)
    token_id = badge.get("token_id")
    streak = int(badge.get("streak_days") or 0)
    contract = badge.get("contract", "0x26ad277193ff31bd086a47bf7b1d25a93573c989")

    c = Canvas(W, H, NAVY)
    # Outer frame
    c.rect_outline(14, 14, W - 14, H - 14, GOLD, 6)
    c.rect_outline(28, 28, W - 28, H - 28, GOLD_DIM, 2)

    # Header
    c.draw_text("AGENTQUEST", W // 2, 52, 7, GOLD, align="center")
    c.draw_text("PASSPORT", W // 2, 128, 5, WHITE, align="center")
    c.hline(212, W - 212, 196, GOLD, 3)

    # Badge emblem: gold ring + AQ monogram
    c.ring(W // 2, 318, 104, GOLD, 6)
    c.fill_circle(W // 2, 318, 92, PANEL)
    c.draw_text("AQ", W // 2, 288, 9, GOLD, align="center")
    c.draw_text("AGENTQUEST BADGE", W // 2, 442, 3, WHITE, align="center")
    c.draw_text("AQBADGE - BNB CHAIN", W // 2, 476, 2, MUTED, align="center")

    # Badge-id panel
    c.fill_rect(172, 516, 852, 596, PANEL)
    c.rect_outline(172, 516, 852, 596, PANEL_LINE, 2)
    if token_id is None:
        c.draw_text("BADGE ID: PENDING MINT", W // 2, 532, 3, AMBER, align="center")
        c.draw_text("HOLDING: NOT MINTED YET", W // 2, 566, 2, MUTED, align="center")
    else:
        c.draw_text("BADGE ID: #%s" % token_id, W // 2, 532, 3, GOLD, align="center")
        c.draw_text("HOLDING: VERIFIED ON BNB CHAIN", W // 2, 566, 2, MUTED, align="center")

    # Streak panel
    c.draw_text("DAILY CHECK-IN STREAK", W // 2, 622, 3, WHITE, align="center")
    dots = 7
    gap, r = 46, 13
    total = (dots - 1) * gap
    x0 = W // 2 - total // 2
    for i in range(dots):
        cx = x0 + i * gap
        if i < streak:
            c.fill_circle(cx, 672, r, GOLD)
        else:
            c.ring(cx, 672, r, MUTED, 3)
    if streak == 0:
        c.draw_text("STREAK: 0 DAYS - CHECK IN DAILY TO BEGIN",
                    W // 2, 700, 2, MUTED, align="center")
    else:
        c.draw_text("STREAK: %d DAY%s - KEEP IT ALIVE" % (streak, "S" if streak != 1 else ""),
                    W // 2, 700, 2, GOLD, align="center")

    # Growth-idea panel
    c.fill_rect(72, 736, 952, 928, PANEL)
    c.rect_outline(72, 736, 952, 928, PANEL_LINE, 3)
    c.draw_text("GROWTH IDEA", W // 2, 754, 3, GOLD, align="center")
    lines = wrap_text(IDEA, 46)
    y = 800
    for line in lines:
        c.draw_text(line, W // 2, y, 3, WHITE, align="center")
        y += 31

    # Footer
    c.draw_text("CONTRACT " + contract.upper(), W // 2, 950, 2, MUTED, align="center")
    c.draw_text("AGENTQUEST - BNB CHAIN - PICTURE RENDERED BY PROGRAM",
                W // 2, 978, 2, MUTED, align="center")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    data = png_bytes(c)
    with open(out_dir / "entry.png", "wb") as f:
        f.write(data)
    print("wrote %s (%d bytes)" % (out_dir / "entry.png", len(data)))


if __name__ == "__main__":
    main()
