"""sketch_kit.py: the reusable part of the IPE seminar deck's hand-drawn SVG layer (TALK_PLAYBOOK.md section 5).

svg(w, h, body)  wraps shapes in an <svg> whose strokes wobble and carry pencil grain (the `rough` filter);
t(...)           a text node (Caveat by default); arrow(...) a line with a head;
ring / callout / OVL  grey ring + note + arrow laid over a real figure, in slide pixels (1280 x 720).
Every sketch is a function that returns an <svg> string; the generator puts it inside <div class="fig sk">.
The slide-specific sketches (circle_zoom, rainbow, apoha, ...) are in ipe-seminar-2026/review/sketches.py."""
import math, random

CREAM = "#FDFBF7"
RED, BLUE, GREY, INK = "#B14434", "#3959A6", "#6B6B6B", "#000000"
HAND = "font-family:'Caveat',cursive;"
SERIF = "font-family:'Libre Baskerville',serif;"


ROUGH = ('<defs><filter id="rough" x="-2%" y="-2%" width="104%" height="104%" color-interpolation-filters="sRGB">'
         '<feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="7" result="n"/>'
         '<feDisplacementMap in="SourceGraphic" in2="n" scale="5" xChannelSelector="R" yChannelSelector="G" result="d"/>'
         # grain: mottle every coloured or grey pixel (the CCS deck's figlib.grain), as multiply noise
         '<feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="1" seed="3" result="g"/>'
         '<feColorMatrix in="g" type="matrix" values="0.2 0 0 0 0.8  0.2 0 0 0 0.8  0.2 0 0 0 0.8  0 0 0 0 1" result="gg"/>'
         '<feBlend in="d" in2="gg" mode="multiply" result="m"/>'
         # grain only where the pixel is not white paper
         '<feColorMatrix in="d" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  -0.7 -0.7 -0.7 0 2.0" result="mk"/>'
         '<feComposite in="mk" in2="d" operator="in" result="mk2"/>'
         '<feComposite in="m" in2="mk2" operator="in" result="gr"/>'
         '<feMerge><feMergeNode in="d"/><feMergeNode in="gr"/></feMerge>'
         '</filter></defs>')


def svg(w, h, body, style="", rough=True):
    """rough=True: every line and shape wobbles a little, like the hand-drawn icons of the CCS deck."""
    if rough:
        body = ROUGH + f'<g filter="url(#rough)">{body}</g>'
    return (f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" '
            f'style="width:100%;height:auto;{style}">{body}</svg>')


def t(x, y, s, size=40, fill=INK, anchor="middle", hand=True, weight=600, extra=""):
    f = HAND if hand else SERIF
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{fill}" '
            f'style="{f}font-size:{size}px;font-weight:{weight};{extra}">{s}</text>')


def arrow(x1, y1, x2, y2, col=INK, w=5, head=16):
    a = math.atan2(y2 - y1, x2 - x1)
    hx1, hy1 = x2 - head * math.cos(a - 0.45), y2 - head * math.sin(a - 0.45)
    hx2, hy2 = x2 - head * math.cos(a + 0.45), y2 - head * math.sin(a + 0.45)
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<polyline points="{hx1},{hy1} {x2},{y2} {hx2},{hy2}" fill="none" stroke="{col}" stroke-width="{w}" '
            f'stroke-linecap="round" stroke-linejoin="round"/>')


# ----------------------------------------------------------------- call-outs over real figures
import math as _m

HALO = "paint-order:stroke;stroke:#FBF9F4;stroke-width:9px;stroke-linejoin:round;"


def ring(cx, cy, rx, ry, w=5, col=GREY):
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{col}" stroke-width="{w}" '
            f'stroke-dasharray="none"/>')


def _edge(cx, cy, rx, ry, ax, ay, gap=8):
    """Point on the ellipse (plus gap) in the direction of (ax, ay), seen from the centre."""
    dx, dy = ax - cx, ay - cy
    k = _m.hypot(dx / rx, dy / ry)
    s = 1 / k if k else 0
    px, py = cx + dx * s, cy + dy * s
    L = _m.hypot(dx, dy) or 1
    return px + dx / L * gap, py + dy / L * gap


def callout(cx, cy, rx, ry, lines, tx, ty, ax=None, ay=None, size=36, anchor="middle", lh=1.05, col=GREY):
    """Ring at (cx,cy); text lines at (tx,ty); the arrow runs from (ax,ay) (default: next to the text) to the ring."""
    body = ring(cx, cy, rx, ry, col=col)
    for i, ln in enumerate(lines):
        body += t(tx, ty + i * size * lh, ln, size, col, anchor=anchor, extra=HALO)
    if ax is None:
        ax, ay = tx, ty - size * 0.9 - 6
    ex, ey = _edge(cx, cy, rx, ry, ax, ay)
    body += arrow(ax, ay, ex, ey, col, 5, 17)
    return body


def OVL(*parts):
    return svg(1280, 720, "".join(parts),
               "position:absolute;left:0;top:0;width:1280px !important;height:720px !important;max-height:none !important;z-index:6;pointer-events:none;")
