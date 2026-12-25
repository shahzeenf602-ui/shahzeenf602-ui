"""Theme and data-card renderers. Palette: Espresso, Lavender, Soft Cream."""
import datetime as dt
import math
from xml.sax.saxutils import escape

ESPRESSO, LAVENDER, CREAM = "#3B2928", "#C8B6E2", "#F5F0E8"
SERIF = "'Cormorant Garamond',Georgia,'Times New Roman',serif"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MOTION = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"


def mix(a, b, t):
    """Blend two palette colours, so every shade stays inside the theme."""
    return "#" + "".join(f"{round(int(a[i:i+2],16)*(1-t)+int(b[i:i+2],16)*t):02X}" for i in (1, 3, 5))


def t(x, y, s, size=16, fill=CREAM, weight=400, anchor="start", cls="", space=0, extra=""):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" text-anchor="{anchor}"'
            f' letter-spacing="{space}" class="{cls}" {extra}>{escape(str(s))}</text>')


def diamond(x, y, r=4, fill=LAVENDER, cls=""):
    return f'<path class="{cls}" d="M{x} {y-r}L{x+r} {y}L{x} {y+r}L{x-r} {y}Z" fill="{fill}"/>'


def doc(w, h, label, body, css=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{escape(label)}">'
            f'<title>{escape(label)}</title><style>text{{font-family:{SANS}}}.s{{font-family:{SERIF}}}{css}{MOTION}</style>{body}</svg>\n')


def panel(w, h, label, body, css="", bg=ESPRESSO, ink=CREAM, accent=LAVENDER):
    """Framed card with a soft corner glow, inner hairline and corner marks."""
    frame = (f'<defs><radialGradient id="glow"><stop offset="0" stop-color="{accent}" stop-opacity=".22"/>'
             f'<stop offset="1" stop-color="{accent}" stop-opacity="0"/></radialGradient>'
             f'<clipPath id="card"><rect width="{w}" height="{h}" rx="20"/></clipPath></defs>'
             f'<g clip-path="url(#card)"><rect width="{w}" height="{h}" fill="{bg}"/>'
             f'<circle class="gl" cx="{w-40}" cy="0" r="{min(w*.4,260):.0f}" fill="url(#glow)"/>'
             f'<circle class="gl" cx="0" cy="{h}" r="{min(w*.3,200):.0f}" fill="url(#glow)" style="animation-delay:-4s"/></g>'
             f'<rect x="7" y="7" width="{w-14}" height="{h-14}" rx="15" fill="none" stroke="{ink}" stroke-opacity=".16"/>')
    for x, y, dx, dy in ((15, 15, 1, 1), (w-15, 15, -1, 1), (15, h-15, 1, -1), (w-15, h-15, -1, -1)):
        frame += f'<path d="M{x} {y+14*dy}V{y}H{x+14*dx}" fill="none" stroke="{accent}" stroke-width="1.5"/>'
    css = ".gl{animation:gl 8s ease-in-out infinite}@keyframes gl{50%{opacity:.45}}" + css
    return doc(w, h, label, frame + body, css)


def heading(title, note, w):
    b = t(w/2, 46, title.upper(), 22, CREAM, 600, "middle", "s", 5)
    b += f'<path d="M{w/2-96} 62H{w/2-12}M{w/2+12} 62H{w/2+96}" stroke="{LAVENDER}" stroke-opacity=".7"/>' + diamond(w/2, 62)
    if note:
        b += t(w/2, 82, note, 12, LAVENDER, 400, "middle", space=.6)
    return b


def stats(d):
    values = d["tiles"]
    b = heading("GitHub Statistics", d["note"], 840)
    hero, label = values[0]
    b += (f'<circle cx="160" cy="217" r="88" fill="none" stroke="{CREAM}" stroke-opacity=".12" stroke-width="2"/>'
          f'<circle class="o" cx="160" cy="217" r="88" fill="none" stroke="{LAVENDER}" stroke-width="3" stroke-linecap="round" stroke-dasharray="120 156"/>'
          f'<circle cx="160" cy="217" r="74" fill="{LAVENDER}" fill-opacity=".10"/>'
          + t(160, 230, hero, 46, CREAM, 700, "middle", "s"))
    head, _, tail = str(label).partition(", ")
    b += t(160, 328, head.upper(), 12, CREAM, 600, "middle", space=2) + t(160, 346, tail, 12, LAVENDER, 400, "middle")
    for i, (value, name) in enumerate(values[1:6]):
        y = 108 + i * 50
        b += (diamond(318, y+20, 4, LAVENDER, "p")
              + t(338, y+25, str(name).split(",")[0], 16, CREAM)
              + t(790, y+28, value, 26, LAVENDER, 700, "end", "s")
              + f'<path d="M318 {y+42}H792" stroke="{CREAM}" stroke-opacity=".13"/>')
    return panel(840, 372, "GitHub statistics: " + "; ".join(f"{n}: {v}" for v, n in values), b,
                 ".o{transform-origin:160px 217px;animation:o 14s linear infinite}@keyframes o{to{transform:rotate(360deg)}}"
                 ".p{animation:p 3s ease-in-out infinite}@keyframes p{50%{opacity:.3}}")


def langs(d):
    total = d.get("total") or sum(d["langs"].values()) or 1
    items = sorted(d["langs"].items(), key=lambda kv: -kv[1])
    top = items[:5]
    rest = sum(v for _, v in items[5:])
    if rest:
        top.append(("Other", rest))
    shades = [LAVENDER, CREAM, mix(ESPRESSO, LAVENDER, .66), mix(ESPRESSO, CREAM, .55), mix(ESPRESSO, LAVENDER, .42), mix(ESPRESSO, CREAM, .3)]
    b = heading("Languages", d["lang_note"], 840)
    r, cx, cy = 76, 170, 206
    circ, offset = 2 * math.pi * r, 0.0
    b += f'<g transform="rotate(-90 {cx} {cy})">'
    for (_, v), c in zip(top, shades):
        arc = circ * v / total
        b += (f'<circle class="a" cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{c}" stroke-width="22"'
              f' stroke-dasharray="{max(arc-1.5, .8):.2f} {circ:.2f}" stroke-dashoffset="{-offset:.2f}"/>')
        offset += arc
    b += "</g>"
    if top:
        b += (t(cx, cy+4, f"{100*top[0][1]/total:.0f}%", 30, CREAM, 700, "middle", "s")
              + t(cx, cy+24, top[0][0], 12, LAVENDER, 400, "middle"))
    for i, ((name, v), c) in enumerate(zip(top, shades)):
        y = 116 + i * 34
        pct = v / total
        b += (diamond(338, y-5, 6, c) + t(356, y, name, 16, CREAM, 600)
              + f'<rect x="490" y="{y-10}" width="230" height="7" rx="3.5" fill="{CREAM}" fill-opacity=".1"/>'
              + f'<rect class="bar" style="animation-delay:{i*.3}s" x="490" y="{y-10}" width="{max(230*pct, 3):.1f}" height="7" rx="3.5" fill="{c}"/>'
              + t(792, y, f"{100*pct:.1f}%", 15, CREAM, 400, "end"))
    return panel(840, 328, "Language distribution: " + ", ".join(f"{n} {100*v/total:.1f}%" for n, v in top), b,
                 ".a{animation:a 5s ease-in-out infinite}@keyframes a{50%{stroke-width:18px}}"
                 ".bar{animation:bar 4s ease-in-out infinite}@keyframes bar{50%{opacity:.6}}")


ICONS = [
    "M-13-10h26v23h-26zM-13-3h26M-7-14v7M7-14v7M-6 5l4 4 8-8",        # calendar
    "M-15-10h11l4 5h15v17h-30z",                                       # folder
    "M-6-9l-10 9 10 9M6-9l10 9-10 9M3-13l-6 26",                       # code
    "M0-15l14 5v9c0 9-6 14-14 17C-8 13-14 8-14-1v-9zM-6-1l4 4 8-8",    # shield
]


def trophies(d):
    b = heading("Milestones", "drawn from repository and contribution data", 840)
    for i, (big, l1, l2) in enumerate(d["milestones"]):
        x = 123 + i * 198
        b += (f'<g class="f" style="animation-delay:{i*.6}s">'
              f'<path d="M{x-16} 160l-12 40 14-6 8 12 8-34zM{x+16} 160l12 40-14-6-8 12-8-34z" fill="{LAVENDER}" fill-opacity=".35"/>'
              f'<circle cx="{x}" cy="142" r="38" fill="{ESPRESSO}" stroke="{LAVENDER}" stroke-width="2"/>'
              f'<circle class="o" style="transform-origin:{x}px 142px" cx="{x}" cy="142" r="44" fill="none" stroke="{CREAM}" stroke-opacity=".45" stroke-dasharray="2 8"/>'
              f'<path transform="translate({x} 142)" d="{ICONS[i % 4]}" fill="none" stroke="{CREAM}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></g>'
              + t(x, 240, big, 24, CREAM, 700, "middle", "s") + t(x, 263, l1.upper(), 11, LAVENDER, 700, "middle", space=1.5)
              + t(x, 283, l2, 12, CREAM, 400, "middle", extra='opacity=".75"'))
    return panel(840, 310, "Milestones: " + "; ".join(f"{a}, {c} {e}" for a, c, e in d["milestones"]), b,
                 ".f{animation:f 4s ease-in-out infinite}@keyframes f{50%{transform:translateY(-4px)}}"
                 ".o{animation:o 20s linear infinite}@keyframes o{to{transform:rotate(360deg)}}")


LEVELS = [mix(ESPRESSO, CREAM, .10), mix(ESPRESSO, LAVENDER, .38), mix(ESPRESSO, LAVENDER, .66), LAVENDER, CREAM]


def activity(d):
    """d['days'] is a list of [ISO date, level 0-4]."""
    days = [(dt.date.fromisoformat(a), lv) for a, lv in d["days"]]
    start = days[0][0] - dt.timedelta(days=(days[0][0].weekday() + 1) % 7)
    b = heading("Contribution Activity", d["activity_note"], 840)
    last_month, last_x = None, -99
    for day, lv in days:
        col, row = (day - start).days // 7, (day.weekday() + 1) % 7
        x, y = 31 + col * 14.6, 124 + row * 15
        if row == 0 and day.month != last_month:
            if x - last_x > 34 and x < 785:
                b += t(x, 112, day.strftime("%b"), 11, LAVENDER)
                last_x = x
            last_month = day.month
        anim = f' class="g" style="animation-delay:{col*.08:.2f}s"' if lv else ""
        b += f'<rect{anim} x="{x:.1f}" y="{y}" width="11.4" height="11.4" rx="3" fill="{LEVELS[lv]}"/>'
    b += t(670, 252, "Less", 11, CREAM, anchor="end")
    for i, c in enumerate(LEVELS):
        b += f'<rect x="{680+i*17}" y="242" width="11.4" height="11.4" rx="3" fill="{c}"/>'
    b += t(771, 252, "More", 11, CREAM)
    return panel(840, 278, "Contribution activity: " + d["activity_note"], b,
                 ".g{animation:g 5s ease-in-out infinite}@keyframes g{8%{opacity:.4}16%{opacity:1}}")
