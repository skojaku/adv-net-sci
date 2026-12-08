#!/usr/bin/env python3
"""Generate closing.md: the last five minutes of the course (six slides, house style).

    python3 build.py && marp closing.md --theme-set theme.css --html --allow-local-files --no-stdin -o closing.html

The two sketches are inline SVG (sketch_kit.py), so the deck is written by this script.
Edit the text here, not in closing.md.
"""
import math, os, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import sketch_kit as K  # noqa: E402

# Generated theme pieces are not committed (see .gitignore); take them from the slide skill.
for f in ("brush-hot.png", "brush-cool.png", "grain.png"):
    dst = os.path.join(HERE, "figures", f)
    if not os.path.exists(dst):
        for src in (os.path.expanduser(f"~/.claude/skills/slide/house/{f}"),
                    os.path.expanduser(f"~/Documents/projects/talk-ipe-honkong-2027/figures/{f}")):
            if os.path.exists(src):
                shutil.copy(src, dst)
                break

PALE_BLUE, PALE = "#C9D3EC", "#E4E1DA"


def disc(x, y, r=26, fill="#FDFBF7", stroke=K.INK, w=4):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{w}"/>'


def line(x1, y1, x2, y2, col=K.INK, w=4, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"{d}/>'


def sketch_node():
    """Left: a node alone. Right: the same node with its neighbours."""
    b = ""
    # left: alone
    b += disc(170, 190, 34, K.RED)
    b += K.t(170, 290, "alone", 44, K.GREY)
    b += K.t(170, 338, "nothing to compute", 36, K.GREY)
    # right: with neighbours
    cx, cy = 660, 190
    nb = [(cx + 165 * math.cos(a), cy + 150 * math.sin(a)) for a in
          [math.radians(d) for d in (-150, -95, -35, 20, 85, 150)]]
    far = [(940, 70), (950, 300), (400, 60), (395, 320)]
    edges_far = [(2, 0), (3, 0), (3, 1), (4, 1), (1, 2), (0, 2), (5, 3), (0, 3)]
    for i, j in edges_far:
        b += line(*nb[i], *far[j], col=K.GREY, w=3)
    for i, j in [(0, 1), (2, 3), (4, 5)]:
        b += line(*nb[i], *nb[j], col=K.GREY, w=3)
    for p in nb:
        b += line(cx, cy, *p, col=K.INK, w=5)
    for p in far:
        b += disc(*p, 17, PALE, K.GREY, 3)
    for p in nb:
        b += disc(*p, 25, PALE_BLUE, K.BLUE, 4)
    b += disc(cx, cy, 34, K.RED)
    b += K.t(670, 408, "degree, centrality, community, embedding", 40, K.BLUE)
    b += K.arrow(260, 190, 372, 190, K.GREY, 5, 16)
    return K.svg(1000, 430, b, "max-height:430px;")


def sketch_karate():
    """Citations per year of Zachary (1977): a sketch, no numbers on the y axis."""
    x0, x1, yb = 110, 930, 330
    x02 = 610                                   # 2002
    b = line(x0, yb, x1 + 20, yb, K.INK, 4) + line(x0, yb, x0, 40, K.INK, 4)
    # the curve: low and flat, then a steep rise after 2002
    flat = [(x0 + 6, yb - 10), (200, yb - 16), (300, yb - 11), (400, yb - 18), (500, yb - 13), (x02, yb - 20)]
    rise = [(x02, yb - 20), (680, yb - 60), (750, yb - 125), (820, yb - 205), (900, yb - 285)]
    b += f'<polyline points="{" ".join(f"{x},{y}" for x, y in flat)}" fill="none" stroke="{K.GREY}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
    b += f'<polyline points="{" ".join(f"{x},{y}" for x, y in rise)}" fill="none" stroke="{K.RED}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
    b += line(x02, yb + 4, x02, 120, K.GREY, 3, "8 8")
    b += K.t(x0, yb + 48, "1977", 38, K.INK) + K.t(x02, yb + 48, "2002", 38, K.INK)
    b += K.t(60, 185, "citations per year", 36, K.GREY, extra="transform-box:fill-box;transform-origin:center;transform:rotate(-90deg);")
    b += K.t(360, 250, "same paper, same quality", 42, K.GREY)
    b += K.t(x02 - 20, 62, "Girvan &amp; Newman use it", 38, K.GREY, anchor="end")
    b += K.t(x02 - 20, 102, "to test community detection", 38, K.GREY, anchor="end")
    b += K.t(905, yb + 48, "today", 38, K.INK)
    return K.svg(1000, 400, b, "max-height:410px;")


CCM = ("S. Kojaku et al. Community-centric modeling of citation dynamics. Nat. Commun. (2026).  "
       "Q. Ke et al. Defining and identifying Sleeping Beauties in science. PNAS (2015).")
CREDIT = "Photo: Fernando Frazão / Agência Brasil, Rio 2016, CC BY 3.0 BR (cropped)"

DECK = f"""---
marp: true
theme: house
paginate: true
math: katex
html: true
footer: ""
---

<style>
section.L-d .overlay.r {{ left: auto; right: 44px; }}
section.L-d .overlay .big {{ font-size: 44px; line-height: 1.25; font-weight: 700; }}
section.L-d .overlay .q {{ font-family: 'Libre Baskerville', Georgia, serif; font-style: italic; font-size: 40px; line-height: 1.35; }}
section.L-d .overlay .who {{ display: block; margin-top: 8px; font-size: 24px; color: #6b6b6b; }}
section .fig.sk {{ width: 1000px; margin: 0 auto; }}
</style>

<!-- _class: L-f -->

## What does network science teach you about your <span class="hot">life</span>?

<!--
[1] The last 5 to 6 minutes of the course. Six slides: 0.5 + 1 + 1 + 1 + 1.5 + 1 min.
Ask the room and take one or two answers before the next slide.
-->

---

<!-- _class: L-a -->

## A node is described by its neighbours

<div class="fig sk">{sketch_node()}</div>

<p class="take">Your tastes come from <span class="hot">your neighbours</span> too.</p>

<!--
[2] Everything we computed in this course came from the links: degree, centrality (M06), community (M05),
embedding (M08), a GNN's message passing (M09). A node without links has nothing to compute.
The same holds for a person: what you think and like depends partly on who is around you.
-->

---

<!-- _class: L-d -->

## Usain Bolt ran 100 m in 9.58 s. Who is the second fastest?

<div class="fig">

![](assets/bolt_pose.jpg)

</div>

<div class="overlay r">

<span class="big">Usain Bolt: 100 m in <span class="hot">9.58 s</span></span>
The second fastest ran 9.69 s. Who is it? 🤔

<span class="credit">{CREDIT}</span>

</div>

<!--
[3] Example: success. Ask the room; wait. Almost nobody knows.
Answer (say it, it is not on the slide): Tyson Gay (2009) and Yohan Blake (2012), both 9.69 s. That is 1% slower than Bolt.
Performance differs by 1%. Fame differs by far more than 1%.
World record 9.58 s: Berlin, 16 Aug 2009. The photo is the Rio 2016 final (he ran 9.81 s there).
Check before class that 9.69 s is still the second-fastest time (true as of my last information).
Optional joke: "I also run. Nobody takes my picture."
-->

---

<!-- _class: L-d -->

## Performance is about you. Success is about us.

<div class="fig">

![](assets/bolt_fans.jpg)

</div>

<div class="overlay">

<span class="q">“Performance is about <span class="cool">you</span>. … Success, however, is about <span class="hot">us</span>.”</span>
<span class="who">Albert-László Barabási, <i>The Formula</i> (2018)</span>

<span class="credit">{CREDIT}</span>

</div>

<!--
[4] Same person, same day, the other half of the picture. He ran alone; the success is the people at the fence.
Barabási: performance is what you do; success is how the people around you respond to it. Success is a property of the network.
-->

---

<!-- _class: L-a -->
<!-- _footer: "{CCM}" -->

## The karate club paper: few citations for 25 years

<div class="fig sk">{sketch_karate()}</div>

<p class="take">Citations also depend on the <span class="hot">community</span>.</p>

<!--
[5] My own research in one slide (Community-centric modeling of citation dynamics, Nat. Comm. 2026).
In science, performance = the quality of a paper; success = citations.
Zachary's karate club paper (1977), which you used in this course: few citations until Girvan and Newman (2002) used it
as a benchmark for community detection. Ke et al. (PNAS 2015) date its awakening to 2005. The paper did not change. The community did.
A high-quality paper does not always get many citations, and a highly cited paper is not always high quality.
Our model: a paper is cited when a community's attention is near it. Citations are success given by the people around the paper.
The curve is a sketch, not data: no numbers on the vertical axis.
-->

---

<!-- _class: L-f -->

## Take care of the <span class="hot">people around you</span>.

You need them to succeed.

They need you to succeed.

<!--
[6] The message. Whether you succeed is not decided by you alone: it also depends on who you are with.
You cannot succeed without someone's help, and you have the power to make someone else succeed.
Optional joke to end: "You can start with the course evaluation."
-->
"""

open(os.path.join(HERE, "closing.md"), "w").write(DECK)
print("wrote closing.md")
