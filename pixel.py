#!/usr/bin/env python3
"""Workshop-and-pipeline pixel banner for Awesome Craft CodeGen. Original scene, no brand marks."""
from pathlib import Path

P = 8
W = 100
H = 34  # 800x272
out = []


def r(x, y, w, h, c, cls=None, extra=""):
    a = f' class="{cls}"' if cls else ""
    out.append(
        f'<rect x="{x*P}" y="{y*P}" width="{w*P}" height="{h*P}" fill="{c}"{a}{extra}/>'
    )


# 3x5 pixel font
F = {
    "A": ["010", "101", "111", "101", "101"],
    "B": ["110", "101", "110", "101", "110"],
    "C": ["011", "100", "100", "100", "011"],
    "D": ["110", "101", "101", "101", "110"],
    "E": ["111", "100", "110", "100", "111"],
    "F": ["111", "100", "110", "100", "100"],
    "G": ["011", "100", "101", "101", "011"],
    "H": ["101", "101", "111", "101", "101"],
    "I": ["111", "010", "010", "010", "111"],
    "L": ["100", "100", "100", "100", "111"],
    "M": ["101", "111", "111", "101", "101"],
    "N": ["110", "111", "101", "101", "101"],
    "O": ["010", "101", "101", "101", "010"],
    "P": ["110", "101", "110", "100", "100"],
    "R": ["110", "101", "110", "101", "101"],
    "S": ["011", "100", "010", "001", "110"],
    "T": ["111", "010", "010", "010", "010"],
    "U": ["101", "101", "101", "101", "011"],
    "V": ["101", "101", "101", "101", "010"],
    "Y": ["101", "101", "010", "010", "010"],
    " ": ["000", "000", "000", "000", "000"],
}

style = """
<style>
.tw{animation:tw 2.4s steps(2) infinite}
.tw2{animation:tw 3.1s steps(2) infinite .8s}
.tw3{animation:tw 1.9s steps(2) infinite 1.4s}
@keyframes tw{0%,100%{opacity:1}50%{opacity:.15}}
.blink{animation:tw 1s steps(1) infinite}
.glow{animation:glow 1.6s steps(3) infinite}
.glow2{animation:glow 1.8s steps(3) infinite .5s}
.glow3{animation:glow 2s steps(3) infinite 1s}
@keyframes glow{0%,100%{opacity:.35}50%{opacity:1}}
.pulse{animation:pulse 1.4s steps(2) infinite}
@keyframes pulse{0%,100%{opacity:.45}50%{opacity:1}}
.led{animation:led 1.2s steps(2) infinite}
.led2{animation:led 1.6s steps(2) infinite .4s}
.led3{animation:led 2s steps(2) infinite .8s}
@keyframes led{0%,100%{opacity:1}50%{opacity:.2}}
</style>
"""


def glyph(ch, x, y, col="#dce8e4"):
    rows = F[ch]
    for dy, row in enumerate(rows):
        for dx, bit in enumerate(row):
            if bit == "1":
                r(x + dx, y + dy, 1, 1, col)


# Ink and teal workshop (original palette, not a product colourway)
wall = ["#0c1416", "#10181c", "#141e22", "#182428", "#1c2a30", "#203038", "#243640"]
for i, c in enumerate(wall):
    r(0, i * 4, W, 4, c)
r(0, 28, W, 6, "#0a1012")
r(0, 28, W, 1, "#3a5a58")

title = "CRAFT CODEGEN"
tx, ty = 24, 2
for i, ch in enumerate(title):
    glyph(ch, tx + i * 4, ty, "#dce8e4")

for i, x in enumerate(range(4, 96, 6)):
    cls = ["led", "led2", "led3"][i % 3]
    col = ["#7ec8b8", "#c8b070", "#6a9cbc", "#8fbf90"][i % 4]
    r(x, 8, 1, 1, col, cls)

r(2, 26, 96, 2, "#3a5a58")
r(2, 28, 96, 5, "#12181a")
r(2, 28, 96, 1, "#6a8a86")

# Left: a code-editor crate with a blinking cursor
r(6, 13, 22, 13, "#121c20")
r(6, 13, 22, 1, "#7ec8b8")
r(8, 15, 18, 9, "#0e1618")
r(9, 16, 7, 1, "#6a9cbc", "led")
r(9, 18, 12, 1, "#3a5a58")
r(9, 20, 9, 1, "#8fbf90", "led2")
r(9, 22, 1, 1, "#c8b070", "blink")
r(8, 26, 1, 1, "#2a3a38")
r(25, 26, 1, 1, "#2a3a38")

r(28, 20, 6, 1, "#4a6a68")

# Centre: a token-to-code pipeline
r(34, 14, 34, 12, "#10181c")
r(34, 14, 34, 1, "#c8b070")
r(36, 16, 6, 4, "#1a2628")
r(37, 17, 4, 1, "#7ec8b8", "led")
r(42, 18, 4, 1, "#4a6a68")
r(46, 16, 8, 4, "#1a2628")
r(48, 17, 4, 2, "#c8b070", "glow")
r(54, 18, 4, 1, "#4a6a68")
r(58, 16, 8, 4, "#1a2628")
r(60, 17, 4, 1, "#8fbf90", "glow2")
r(40, 22, 20, 2, "#162022")
r(42, 22, 16, 1, "#6a9cbc", "led3")

r(68, 20, 6, 1, "#4a6a68")

# Right: a test board with passing and waiting lights
r(74, 13, 20, 13, "#10181c")
r(74, 13, 20, 1, "#8fbf90")
r(76, 16, 16, 2, "#1a2628")
r(78, 16, 4, 1, "#8fbf90", "glow")
r(76, 19, 16, 2, "#1a2628")
r(78, 19, 4, 1, "#8fbf90", "glow2")
r(76, 22, 16, 2, "#1a2628")
r(78, 22, 4, 1, "#c8b070", "pulse")

out.append(
    f'<text x="{8}" y="{H*P-8}" font-family="monospace" font-size="12" fill="#b8d4cc">'
    f"&gt; tokens in, tests out"
    f'<tspan class="blink">_</tspan></text>'
)

svg = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W*P} {H*P}" '
    f'width="{W*P}" height="{H*P}" shape-rendering="crispEdges">'
    + style
    + "".join(out)
    + "</svg>"
)
dest = Path(__file__).resolve().parent / "assets" / "craft-codegen.svg"
dest.write_text(svg)
print(f"wrote {dest} ({dest.stat().st_size} bytes)")
