"""SVG renderers for the data-driven cards. Used by update_cards.py."""
import datetime as dt
from xml.sax.saxutils import escape

BG, FG, AC = "#252B33", "#C9E4F2", "#FFD447"
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
MOTION = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"


def svg(w, h, label, body, css="", bg=BG):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{escape(label)}">'
            f'<title>{escape(label)}</title><style>text{{font-family:{FONT}}}.m{{font-family:{MONO}}}{css}{MOTION}</style>'
            f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18" fill="{bg}" stroke="{FG}" stroke-opacity=".22"/>{body}</svg>\n')


def t(x, y, s, size=16, fill=FG, weight=400, anchor="start", extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" text-anchor="{anchor}" {extra}>{escape(str(s))}</text>'


def heading(title, note, w):
    return (t(28, 42, title, 22, AC, 700) + t(w - 28, 42, note, 13, FG, 400, "end", 'opacity=".75"')
            + f'<rect x="28" y="54" width="46" height="3" rx="1.5" fill="{AC}"/>')


def stats(d):
    b = heading("GitHub Statistics", d["note"], 840)
    for i, (value, label) in enumerate(d["tiles"]):
        x, y = 28 + (i % 3) * 266, 76 + (i // 3) * 106
        b += (f'<rect x="{x}" y="{y}" width="252" height="92" rx="12" fill="{FG}" fill-opacity=".07"/>'
              f'<rect class="p" style="animation-delay:{i*.4}s" x="{x}" y="{y+22}" width="4" height="48" rx="2" fill="{AC}"/>'
              + t(x + 22, y + 46, value, 30, FG, 700) + t(x + 22, y + 72, label, 14, FG, 400, extra='opacity=".8"'))
    return svg(840, 300, "GitHub statistics", b,
               ".p{animation:p 3s ease-in-out infinite}@keyframes p{50%{opacity:.35}}")


def langs(d):
    total = sum(d["langs"].values()) or 1
    items = sorted(d["langs"].items(), key=lambda kv: -kv[1])
    top = items[:6]
    rest = sum(v for _, v in items[6:])
    if rest:
        top.append(("Other", rest))
    shades = [(AC, 1), (FG, 1), (AC, .65), (FG, .65), (AC, .4), (FG, .4), (FG, .25)]
    b = heading("Top Languages", d["lang_note"], 840)
    b += '<clipPath id="bar"><rect x="28" y="76" width="784" height="18" rx="9"/></clipPath><g clip-path="url(#bar)">'
    x = 28.0
    for (name, v), (c, o) in zip(top, shades):
        wd = 784 * v / total
        b += f'<rect x="{x:.2f}" y="76" width="{max(wd-2,1):.2f}" height="18" fill="{c}" fill-opacity="{o}"/>'
        x += wd
    b += '<rect class="s" x="-60" y="76" width="60" height="18" fill="#fff" fill-opacity=".3"/></g>'
    for i, ((name, v), (c, o)) in enumerate(zip(top, shades)):
        x, y = 28 + (i % 3) * 266, 128 + (i // 3) * 32
        b += (f'<circle cx="{x+7}" cy="{y-5}" r="7" fill="{c}" fill-opacity="{o}"/>'
              + t(x + 24, y, name, 16, FG, 600) + t(x + 225, y, f"{100*v/total:.1f}%", 15, FG, 400, "end"))
    return svg(840, 220, "Language distribution: " + ", ".join(f"{n} {100*v/total:.1f}%" for n, v in top), b,
               ".s{animation:s 4s ease-in-out infinite}@keyframes s{to{transform:translateX(900px)}}")


CUP = "M-13-16h26v7a13 13 0 0 1-26 0zM-13-13h-6a8 8 0 0 0 8 10M13-13h6a8 8 0 0 1-8 10M0 4v8M-9 16h18M-5 12h10"


def trophies(d):
    b = heading("Milestones", "from repository and contribution data", 840)
    for i, (big, l1, l2) in enumerate(d["milestones"]):
        x = 28 + i * 198
        b += (f'<rect x="{x}" y="74" width="190" height="170" rx="14" fill="{FG}" fill-opacity=".07"/>'
              f'<g class="f" style="animation-delay:{i*.5}s"><circle cx="{x+95}" cy="120" r="30" fill="{AC}" fill-opacity=".14"/>'
              f'<path transform="translate({x+95} 120)" d="{CUP}" fill="none" stroke="{AC}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></g>'
              + t(x + 95, 182, big, 22, AC, 700, "middle") + t(x + 95, 207, l1, 13, FG, 600, "middle")
              + t(x + 95, 227, l2, 12, FG, 400, "middle", 'opacity=".75"'))
    return svg(840, 268, "Milestones: " + "; ".join(f"{a} {c} {e}" for a, c, e in d["milestones"]), b,
               ".f{animation:f 3.5s ease-in-out infinite}@keyframes f{50%{transform:translateY(-5px)}}")


LEVEL = [(FG, .10), (AC, .30), (AC, .52), (AC, .76), (AC, 1)]


def activity(d):
    """d['days'] is a list of [ISO date, level 0-4]."""
    days = [(dt.date.fromisoformat(a), lv) for a, lv in d["days"]]
    start = days[0][0] - dt.timedelta(days=(days[0][0].weekday() + 1) % 7)
    b = heading("Contribution Activity", d["activity_note"], 840)
    last_month, last_x = None, -99
    for day, lv in days:
        col, row = (day - start).days // 7, (day.weekday() + 1) % 7
        x, y = 30 + col * 14.7, 96 + row * 15
        if row == 0 and day.month != last_month:
            if x - last_x > 34 and x < 790:
                b += t(x, 84, day.strftime("%b"), 12)
                last_x = x
            last_month = day.month
        c, o = LEVEL[lv]
        cls = f' class="g" style="animation-delay:{col*.08:.2f}s"' if lv else ""
        b += f'<rect{cls} x="{x:.1f}" y="{y}" width="11.5" height="11.5" rx="2.5" fill="{c}" fill-opacity="{o}"/>'
    b += t(676, 224, "Less", 12, anchor="end")
    for i, (c, o) in enumerate(LEVEL):
        b += f'<rect x="{684+i*17}" y="214" width="11.5" height="11.5" rx="2.5" fill="{c}" fill-opacity="{o}"/>'
    b += t(774, 224, "More", 12)
    return svg(840, 244, "Contribution activity calendar", b,
               ".g{animation:g 5s ease-in-out infinite}@keyframes g{8%{opacity:.45}16%{opacity:1}}")
