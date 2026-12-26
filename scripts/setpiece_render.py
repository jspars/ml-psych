#!/usr/bin/env python3
"""Round-10 setpiece renderer — lush stipple trees with a beaded-mesh armature.

Stdlib only (random, struct, zlib): the house style per jason verdict 2026-12-26
(lawsonpsych #37 round-10 spec): FULL noisy crown at pothos-family stipple density,
structural linework degraded into a beaded/stippled armature, effective resolution
deliberately low so a downstream shader pass (noise / dither / blur / pixelation)
has genuine material to finish. Each attempt emits two PNGs:

  <name>-master.png   crunchy native-res render (alpha quantized, no antialiasing)
  <name>-dither.png   Bayer-ordered-dithered posterization of the same field

Deterministic per seed: rerunning reproduces byte-identical files, so verdict
loops iterate parameters instead of regenerating fate.

Usage: python3 scripts/setpiece_render.py <outdir>
"""
import math
import os
import random
import struct
import sys
import zlib

# Settled palette only (FIGMA.md §4) — raw names, no invented colors.
PAPER = (242, 241, 236)      # --paper
CREAM = (229, 227, 222)      # --cream
SAGE = (181, 180, 154)       # --sage (decorative)
SAGE_DEEP = (101, 100, 78)   # --sage-deep
INK_DEEP = (38, 36, 58)      # --ink-deep
LAV_DEEP = (95, 84, 136)     # --lavender-deep

ALPHA_STEPS = (0.26, 0.48, 0.72, 0.92)   # quantized tonal ladder = shader-friendly
BAYER = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]


class Canvas:
    def __init__(self, w, h, bg=PAPER):
        self.w, self.h = w, h
        self.buf = bytearray(bg * (w * h))

    def plot(self, x, y, rgb, alpha):
        if x < 0 or y < 0 or x >= self.w or y >= self.h:
            return
        i = (y * self.w + x) * 3
        for c in range(3):
            self.buf[i + c] = int(self.buf[i + c] * (1 - alpha) + rgb[c] * alpha)

    def dot(self, cx, cy, r, rgb, alpha):
        rr = r * r
        for dy in range(-r, r + 1):
            for dx in range(-r, r + 1):
                if dx * dx + dy * dy <= rr:
                    self.plot(cx + dx, cy + dy, rgb, alpha)

    def upscale_blit(self, k):
        """Native res -> chunky output res (the intentional low-res look)."""
        out = bytearray(len(self.buf) * k * k)
        W = self.w * k
        for y in range(self.h):
            row = y * k * W * 3
            src = y * self.w * 3
            for x in range(self.w):
                blk = self.buf[src + x * 3: src + x * 3 + 3]
                for ky in range(k):
                    base = row + ky * W * 3 + x * k * 3
                    for dx in range(k):
                        out[base + dx * 3: base + dx * 3 + 3] = blk
        return W, self.h * k, out


def write_png(path, w, h, buf):
    def chunk(tag, data):
        c = struct.pack('>I', len(data)) + tag + data
        return c + struct.pack('>I', zlib.crc32(tag + data) & 0xffffffff)
    raw = b''.join(b'\x00' + bytes(buf[y * w * 3:(y + 1) * w * 3]) for y in range(h))
    png = (b'\x89PNG\r\n\x1a\n'
           + chunk(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 2, 0, 0, 0))
           + chunk(b'IDAT', zlib.compress(raw, 6))
           + chunk(b'IEND', b''))
    with open(path, 'wb') as f:
        f.write(png)


def grow(cv, x, y, ang, length, width, depth, rng, segs, tips, p):
    px, py = x, y
    steps = max(2, int(length / 2))
    for s in range(steps):
        droop = p.get('droop', 0.0) * (depth_max - depth) * s / steps
        a = ang + droop
        nx, ny = px + math.cos(a) * 2, py - math.sin(a) * 2
        # armature: beaded strand, denser toward the root end
        cv.dot(int(nx), int(ny), max(1, int(width * 0.5)), INK_DEEP, 0.5 + rng.random() * 0.2)
        if width > 2:
            weave = math.sin(s * 0.9 + phase) * width * 0.7
            cv.dot(int(nx + weave), int(ny + weave * 0.4), 1, SAGE_DEEP, 0.42)
        segs.append((px, py, width))
        px, py = nx, ny
    tips.append((px, py, width, depth))
    if depth <= 0:
        return
    kids = rng.choice((2, 2, 3))
    spread = p.get('spread', 0.55)
    for k in range(kids):
        off = (k - (kids - 1) / 2) * spread + rng.uniform(-0.18, 0.18)
        grow(cv, px, py, ang + off, length * rng.uniform(0.62, 0.78),
             max(1, width * 0.66), depth - 1, rng, segs, tips, p)


depth_max = 5
phase = 0.0


def foliage(cv, tips, segs, rng, p):
    dens = p.get('density', 1.0)
    cell = p.get('cell', 1.7)
    fade = p.get('fade', None)          # ('top'|'bottom', strength)
    top_y = min(t[1] for t in tips)
    span = max(1, max(t[1] for t in tips) - top_y)
    # connective stipple along upper limbs so crowns read as mass, not florets
    for sx, sy, sw in segs:
        if sw < 2 or sy > p['res'][1] * 0.62:
            continue
        for _ in range(rng.randint(1, 3)):
            jx, jy = rng.uniform(-3, 3), rng.uniform(-3, 3)
            col = SAGE_DEEP if rng.random() < 0.8 else INK_DEEP
            cv.dot(int(sx + jx), int(sy + jy), rng.choice((1, 1, 2)), col,
                   rng.choice(ALPHA_STEPS[:3]))
    for tx, ty, tw, td in tips:
        R = p.get('canopy_r', 16) * (0.7 + 0.5 * rng.random())
        k = int(dens * R * R / cell)
        for _ in range(k):
            a = rng.uniform(0, math.tau)
            rad = R * math.sqrt(rng.random())
            x, y = int(tx + math.cos(a) * rad), int(ty + math.sin(a) * rad * 0.82)
            if rng.random() < 0.06:
                col, al = CREAM, ALPHA_STEPS[1]          # rare light leaf fleck
            elif rng.random() < 0.12:
                col, al = SAGE_DEEP, ALPHA_STEPS[3]      # deep anchor cluster
            else:
                col = SAGE_DEEP if rng.random() < 0.75 else INK_DEEP
                al = rng.choice(ALPHA_STEPS[:3])
            if fade:
                side, str_ = fade
                t = (ty - top_y) / span if side == 'top' else 1 - (ty - top_y) / span
                if rng.random() < str_ * (1 - t):
                    continue
            cv.dot(x, y, rng.choice((1, 1, 1, 2)), col, al)


def render(name, p, outdir):
    global phase
    rng = random.Random(p['seed'])
    phase = p.get('phase', 1.7)
    W, H = p.get('res', (420, 420))
    cv = Canvas(W, H)
    segs, tips = [], []
    stems = p.get('stems', 1)
    base_y = H - int(H * 0.06)
    for s in range(stems):
        sx = int(W * (0.5 + (s - (stems - 1) / 2) * p.get('stem_spread', 0.16)))
        ang = math.pi / 2 + rng.uniform(-0.12, 0.12) + (s - (stems - 1) / 2) * 0.35
        grow(cv, sx, base_y, ang, p.get('trunk_len', H * 0.30),
             p.get('trunk_w', 7), depth_max, rng, segs, tips, p)
    # hanging vines / pods for the artifact register
    for _ in range(int(p.get('hangs', 0))):
        _c = rng.choice([t for t in tips if t[3] <= 2] or tips)
        hx, hy = _c[0], _c[1]
        ln = rng.randint(14, 40)
        for v in range(ln):
            cv.dot(int(hx + math.sin(v * 0.35) * 3), int(hy + v), 1,
                   SAGE_DEEP if v % 5 else LAV_DEEP, ALPHA_STEPS[v % 3])
    foliage(cv, tips, segs, rng, p)
    k = p.get('upscale', 2)
    ow, oh, obuf = cv.upscale_blit(k)
    write_png(os.path.join(outdir, name + '-master.png'), ow, oh, obuf)
    # dithered treatment: posterized coverage field + 4x4 Bayer threshold
    lum_paper = sum(PAPER) / 3
    dbuf = bytearray(ow * oh * 3)
    for y in range(oh):
        for x in range(ow):
            i = (y * ow + x) * 3
            lum = (obuf[i] + obuf[i + 1] + obuf[i + 2]) / 3
            cov = max(0.0, min(1.0, (lum_paper - lum) / (lum_paper - 60)))
            thr = BAYER[y % 4][x % 4] / 16.0
            lv = int(cov * 4 + thr - 0.5)
            lv = 0 if lv < 0 else 3 if lv > 3 else lv
            if lv == 0:
                dbuf[i:i + 3] = bytes(PAPER)
                continue
            f = lv / 4.0
            mix = tuple(int(SAGE_DEEP[c] * f + INK_DEEP[c] * (1 - f)) for c in range(3))
            dbuf[i:i + 3] = bytes(mix)
    write_png(os.path.join(outdir, name + '-dither.png'), ow, oh, dbuf)
    print('%s: %dx%d  tips=%d segs=%d' % (name, ow, oh, len(tips), len(segs)))


ATTEMPTS = [
    # wide variety across shape, density, armature visibility, treatment bias
    dict(name='r10-s1-lush-crown', seed=101, canopy_r=19, density=1.6, cell=1.6, trunk_len=126,
         trunk_w=8, spread=0.62, res=(430, 430)),
    dict(name='r10-s2-spreading-oak', seed=202, canopy_r=15, density=1.2, cell=2.0, trunk_len=110,
         trunk_w=9, spread=0.85, droop=-0.10, res=(460, 380)),
    dict(name='r10-s3-bonsai-tiers', seed=303, canopy_r=13, density=1.4, cell=1.8, trunk_len=96,
         trunk_w=7, spread=0.45, droop=0.22, stems=2, stem_spread=0.22, res=(440, 400)),
    dict(name='r10-s4-wispy-multi', seed=404, canopy_r=11, density=0.9, cell=2.4, trunk_len=118,
         trunk_w=5, spread=0.75, stems=3, stem_spread=0.20, hangs=6, res=(420, 420)),
    dict(name='r10-s5-dense-bulb', seed=505, canopy_r=22, density=1.9, cell=1.3, trunk_len=104,
         trunk_w=10, spread=0.5, fade=('top', 0.35), res=(430, 430)),
]

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else 'out'
    os.makedirs(out, exist_ok=True)
    for p in ATTEMPTS:
        render(p['name'], p, out)