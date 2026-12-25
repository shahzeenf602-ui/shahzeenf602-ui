#!/usr/bin/env python3
"""Regenerate the hand-designed SVGs.  Add --with-data to also redraw the data
cards from data/snapshot.json (the daily workflow normally handles those)."""
import json
import pathlib
import random
import sys

import cards
from cards import CREAM, ESPRESSO, LAVENDER, diamond, doc, mix, panel, t

ROOT = pathlib.Path(__file__).resolve().parent.parent
random.seed(11)


def save(name, text):
    (ROOT / "assets" / name).write_text(text, encoding="utf-8")


def banner(name, bg, ink, accent):
    b = ""
    for _ in range(30):
        b += (f'<circle class="d" style="animation-delay:-{random.random()*9:.1f}s" cx="{random.choice([random.randint(30,100), random.randint(740,810)])}" cy="{random.randint(30,320)}"'
              f' r="{random.choice([1,1.5,2,2.5])}" fill="{random.choice([ink, accent])}" fill-opacity=".6"/>')
    left = [(34, 70), (92, 112), (48, 180), (104, 244), (40, 290)]
    for pts in (left, [(840 - x, y) for x, y in left]):
        path = "M" + "L".join(f"{x} {y}" for x, y in pts)
        b += f'<path class="l" d="{path}" fill="none" stroke="{accent}" stroke-opacity=".55" stroke-dasharray="3 7"/>'
        b += "".join(f'<circle class="n" style="animation-delay:{i*.5}s" cx="{x}" cy="{y}" r="4" fill="{accent}"/>' for i, (x, y) in enumerate(pts))
    b += (f'<ellipse class="o" cx="420" cy="175" rx="345" ry="138" fill="none" stroke="{accent}" stroke-opacity=".28" stroke-dasharray="1 11" stroke-width="2"/>'
          + t(420, 82, "PORTFOLIO", 12, accent, 600, "middle", space=8)
          + t(423, 160, "SHAHZEEN FATIMA", 54, ink, 700, "middle", "s", 5)
          + t(421, 198, "AI & ML ENGINEER | COMPUTER VISION | INFORMATION SECURITY", 14, accent, 700, "middle", space=1.8)
          + f'<path d="M250 224H404M436 224H590" stroke="{ink}" stroke-opacity=".35"/>' + diamond(420, 224, 6, accent, "n")
          + f'<path class="run" d="M250 224H590" stroke="{accent}" stroke-width="2" stroke-dasharray="46 600" fill="none"/>')
    for i, line in enumerate(["Building practical technology.", "Exploring intelligent systems.", "Learning. Experimenting. Creating."]):
        b += t(420, 272, line, 22, ink, 400, "middle", "s w", .5, f'font-style="italic" style="animation-delay:{i*4}s" opacity="{int(i==0)}"')
    css = (".d{animation:d 9s ease-in-out infinite}@keyframes d{50%{transform:translate(7px,-16px);opacity:.25}}"
           ".l{animation:l 2s linear infinite}@keyframes l{to{stroke-dashoffset:-20}}"
           ".n{animation:n 3s ease-in-out infinite}@keyframes n{50%{opacity:.35}}"
           ".o{animation:o 3s linear infinite}@keyframes o{to{stroke-dashoffset:-24}}"
           ".w{animation:w 12s infinite}@keyframes w{0%,30%{opacity:1}34%,96%{opacity:0}100%{opacity:1}}"
           ".run{animation:r 5s ease-in-out infinite}@keyframes r{from{stroke-dashoffset:46}to{stroke-dashoffset:-340}}")
    save(name, panel(840, 350, "SHAHZEEN FATIMA. AI & ML ENGINEER | COMPUTER VISION | INFORMATION SECURITY", b, css, bg, ink, accent))


def lanyard():
    bars, x = "", 94
    while x < 262:
        w = random.choice([1.5, 2, 3, 4.5])
        bars += f'<rect x="{x}" y="478" width="{w}" height="24" fill="{ESPRESSO}"/>'
        x += w + 3
    b = (f'<g class="sw"><path d="M120 0L167 122H183L146 0Z" fill="{LAVENDER}"/><path d="M240 0L193 122H177L214 0Z" fill="{mix(ESPRESSO, LAVENDER, .7)}"/>'
         f'<rect x="163" y="114" width="34" height="32" rx="7" fill="{CREAM}" stroke="{LAVENDER}" stroke-width="2"/><circle cx="180" cy="130" r="6" fill="{ESPRESSO}"/>'
         f'<rect x="36" y="144" width="288" height="392" rx="22" fill="{ESPRESSO}" stroke="{LAVENDER}" stroke-width="2"/>'
         f'<rect x="45" y="153" width="270" height="374" rx="16" fill="none" stroke="{CREAM}" stroke-opacity=".18"/>'
         f'<rect x="152" y="160" width="56" height="7" rx="3.5" fill="{CREAM}" fill-opacity=".3"/>'
         + t(182, 198, "DEVELOPER ID", 11, LAVENDER, 700, "middle", space=5)
         + f'<circle class="hl" cx="180" cy="264" r="52" fill="{LAVENDER}" fill-opacity=".18"/><circle cx="180" cy="264" r="42" fill="{CREAM}"/>'
         f'<circle class="ring" cx="180" cy="264" r="49" fill="none" stroke="{LAVENDER}" stroke-width="2" stroke-dasharray="90 12"/>'
         + t(180, 277, "SF", 36, ESPRESSO, 700, "middle", "s", 1)
         + t(181, 350, "SHAHZEEN FATIMA", 21, CREAM, 700, "middle", "s", 1)
         + diamond(180, 366, 4)
         + t(180, 392, "AI & ML ENGINEER", 13, LAVENDER, 700, "middle", space=2)
         + t(180, 414, "Computer Vision", 12, CREAM, 400, "middle") + t(180, 432, "Information Security", 12, CREAM, 400, "middle")
         + t(180, 456, "@shahzeenf602-ui", 12, LAVENDER, 400, "middle")
         + f'<rect x="82" y="470" width="196" height="40" rx="8" fill="{CREAM}"/>{bars}'
         + f'<rect class="scan" x="90" y="474" width="2.5" height="32" fill="{LAVENDER}"/></g>')
    css = (".sw{transform-origin:180px 0;animation:sw 6s ease-in-out infinite}@keyframes sw{0%,100%{transform:rotate(1.6deg)}50%{transform:rotate(-1.6deg)}}"
           ".ring{transform-origin:180px 264px;animation:spin 16s linear infinite}@keyframes spin{to{transform:rotate(360deg)}}"
           ".hl{animation:hl 4s ease-in-out infinite}@keyframes hl{50%{opacity:.25}}"
           ".scan{animation:sc 3s ease-in-out infinite alternate}@keyframes sc{to{transform:translateX(178px)}}")
    save("lanyard.svg", doc(360, 560, "Developer ID card: SHAHZEEN FATIMA, AI & ML Engineer, @shahzeenf602-ui", b, css))


def about():
    b = cards.heading("About Me", "", 840)
    b += (t(420, 108, "Curious about how machines see, learn and stay secure.", 24, CREAM, 400, "middle", "s", extra='font-style="italic"'))
    items = [("Intelligent systems", "Exploring AI, machine learning", "and computer vision."),
             ("Development", "Developing Python-based", "applications."),
             ("Security", "Learning information security", "and secure development."),
             ("Design", "Interested in practical", "engineering and product design.")]
    for i, (title, l1, l2) in enumerate(items):
        x, y = 34 + (i % 2) * 392, 134 + (i // 2) * 100
        b += (f'<rect x="{x}" y="{y}" width="380" height="88" rx="14" fill="{CREAM}" fill-opacity=".06"/>'
              f'<rect class="p" style="animation-delay:{i*.6}s" x="{x}" y="{y+20}" width="3" height="48" fill="{LAVENDER}"/>'
              + t(x+22, y+30, title.upper(), 12, LAVENDER, 700, space=2) + t(x+22, y+54, l1, 15) + t(x+22, y+74, l2, 15))
    save("about.svg", panel(840, 348, "About me: " + " ".join(f"{a} {b_}" for _, a, b_ in items), b,
                            ".p{animation:p 3.5s ease-in-out infinite}@keyframes p{50%{opacity:.25}}"))


def section(name, title, note):
    b = cards.heading(title, note, 840)
    b += f'<path class="run" d="M120 62H720" stroke="{LAVENDER}" stroke-width="2" stroke-dasharray="50 900" fill="none"/>'
    save(name, panel(840, 100, title, b, ".run{animation:r 6s linear infinite}@keyframes r{from{stroke-dashoffset:50}to{stroke-dashoffset:-600}}"))


GROUPS = [("Languages", ["Python", "C++", "JavaScript", "TypeScript", "HTML", "CSS", "SQL"]),
          ("AI & Vision", ["OpenCV", "MediaPipe", "PyTorch", "TensorFlow", "Transformers", "NumPy", "pandas"]),
          ("Web", ["React", "Node.js", "Express", "Tailwind CSS", "Vite", "Streamlit"]),
          ("Databases", ["SQLite", "PostgreSQL"]),
          ("Tools", ["Git", "GitHub", "GitHub Actions", "Jupyter", "n8n", "pytest"]),
          ("CAD & 3D", ["AutoCAD", "Blender"])]


def tech():
    b = cards.heading("Tech Stack", "", 840)
    for i, (group, items) in enumerate(GROUPS):
        y = 88 + i * 52
        b += diamond(40, y+17, 4, LAVENDER, "p") + t(56, y+23, group, 19, LAVENDER, 700, cls="s")
        x = 188
        for j, item in enumerate(items):
            w = int(len(item) * 7.2) + 22
            b += (f'<rect class="c" style="animation-delay:{(i+j)*.25:.2f}s" x="{x}" y="{y+2}" width="{w}" height="31" rx="15.5" fill="{CREAM}" fill-opacity=".07" stroke="{LAVENDER}" stroke-opacity=".55"/>'
                  + t(x+w/2, y+22, item, 13, CREAM, 500, "middle"))
            x += w + 7
        assert x < 830, group
        if i < len(GROUPS) - 1:
            b += f'<path d="M36 {y+43}H804" stroke="{CREAM}" stroke-opacity=".1"/>'
    save("tech.svg", panel(840, 416, "Tech stack: " + "; ".join(f"{g}: {', '.join(i)}" for g, i in GROUPS), b,
                           ".p{animation:p 3s ease-in-out infinite}@keyframes p{50%{opacity:.3}}"
                           ".c{animation:c 6s ease-in-out infinite}@keyframes c{10%{fill-opacity:.22;stroke-opacity:1}20%{fill-opacity:.07}}"))


def project(name, title, tag, lines, tech_items, icon):
    b = (f'<circle class="hl" cx="54" cy="56" r="25" fill="{LAVENDER}" fill-opacity=".16"/>'
         f'<path transform="translate(54 56)" d="{icon}" fill="none" stroke="{LAVENDER}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
         + t(92, 48, tag, 10, LAVENDER, 700, space=1.6) + t(92, 75, title, 25, CREAM, 700, cls="s")
         + "".join(t(30, 114 + i*22, line, 14) for i, line in enumerate(lines))
         + f'<path d="M30 182H380" stroke="{CREAM}" stroke-opacity=".18"/>'
         + f'<path class="run" d="M30 182H380" stroke="{LAVENDER}" stroke-width="2" stroke-dasharray="40 500" fill="none"/>'
         + t(30, 212, tech_items, 12, LAVENDER, 600) + t(380, 214, "→", 20, CREAM, 400, "end", "ar"))
    save(name, panel(410, 240, f"{title}: {' '.join(lines)} Built with {tech_items}.", b,
                     ".hl{animation:hl 4s ease-in-out infinite}@keyframes hl{50%{opacity:.35}}"
                     ".run{animation:r 5s linear infinite}@keyframes r{from{stroke-dashoffset:40}to{stroke-dashoffset:-360}}"
                     ".ar{animation:ar 2s ease-in-out infinite}@keyframes ar{50%{transform:translateX(-5px)}}"))


def projects():
    project("project-liveguard.svg", "LiveGuard", "ACADEMIC SECURITY PROTOTYPE",
            ["Webcam liveness check with random blink,", "head-turn and mouth challenges, passive", "video analysis and an HMAC audit log."],
            "Python  ·  OpenCV  ·  MediaPipe  ·  NumPy", cards.ICONS[3])
    project("project-hospital.svg", "Hospital Monitoring", "GROUP PROJECT · TEAM OF THREE",
            ["Patient records, vital-sign checks and risk", "levels. My part: statistics, visualisations", "and the dashboard."],
            "Python  ·  Streamlit  ·  pandas  ·  Matplotlib", "M-15 1h7l4-11 7 21 5-13 2 3h6")
    project("project-educonnect.svg", "EduConnect", "SCHOOL MANAGEMENT PLATFORM",
            ["Role-based portals for admissions,", "attendance, fee challans, gradebooks", "and PDF reports."],
            "TypeScript  ·  React  ·  Express  ·  SQLite", "M-16-5L0-12l16 7L0 2zM-9-1v9q9 7 18 0v-9M16-5v11")
    project("project-campus.svg", "Campus Connect", "FRONT-END COMMUNITY APP",
            ["Reddit-style space for CS students: clubs,", "posts, events and moderation. Demo data is", "stored in the browser (localStorage)."],
            "React  ·  Vite  ·  Tailwind CSS", "M-14-11h28v18H0l-8 7V7h-6zM-7-4h14M-7 1h9")


def buttons():
    for i, (name, label, sub, fill, ink, icon) in enumerate([
            ("btn-github.svg", "GitHub", "shahzeenf602-ui", CREAM, ESPRESSO, "M-6-8l-8 8 8 8M6-8l8 8-8 8M3-11l-6 22"),
            ("btn-email.svg", "Email", "shahzeenf602@gmail.com", LAVENDER, ESPRESSO, "M-13-9h26v18h-26zM-13-8L0 2l13-10"),
            ("btn-fiverr.svg", "Fiverr", "arhamsalar541", ESPRESSO, CREAM, "M-12-5h24v15h-24zM-5-5v-6H5v6M-12 2h24")]):
        b = (f'<clipPath id="k"><rect width="260" height="72" rx="36"/></clipPath><g clip-path="url(#k)"><rect width="260" height="72" fill="{fill}"/>'
             f'<path class="sh" style="animation-delay:{i*.6}s" d="M-70 0h30l-25 72h-30z" fill="{CREAM}" fill-opacity=".45"/></g>'
             f'<rect x="1" y="1" width="258" height="70" rx="35" fill="none" stroke="{LAVENDER}" stroke-width="1.5"/>'
             f'<circle cx="38" cy="36" r="23" fill="{ink}" fill-opacity=".1"/>'
             f'<path transform="translate(38 36)" d="{icon}" fill="none" stroke="{ink}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
             + t(72, 33, label, 19, ink, 700, cls="s") + t(72, 52, sub, 11.5, ink, 500))
        save(name, doc(260, 72, f"{label}: {sub}", b, ".sh{animation:sh 5s ease-in-out infinite}@keyframes sh{0%,55%{transform:translateX(0)}100%{transform:translateX(420px)}}"))


def footer():
    def wave(y, amp):
        return f"M-420 {y}" + "".join(f" q105 {-amp if i % 2 == 0 else amp} 210 0" for i in range(8))
    b = (t(420, 58, "Thank you for visiting.", 30, CREAM, 400, "middle", "s", extra='font-style="italic"')
         + t(420, 86, "Open to thoughtful collaboration on intelligent, secure systems.", 14, CREAM, 400, "middle")
         + f'<path class="a" d="{wave(126, 30)}" fill="none" stroke="{LAVENDER}" stroke-width="2"/>'
         + f'<path class="a b" d="{wave(132, 22)}" fill="none" stroke="{CREAM}" stroke-opacity=".4"/>'
         + t(423, 172, "SHAHZEEN FATIMA", 13, LAVENDER, 700, "middle", space=6))
    save("footer.svg", panel(840, 196, "Thank you for visiting. SHAHZEEN FATIMA.", b,
                             ".a{animation:a 10s linear infinite}.b{animation-duration:16s}@keyframes a{to{transform:translateX(420px)}}"))


def main():
    banner("banner.svg", ESPRESSO, CREAM, LAVENDER)
    banner("banner-light.svg", CREAM, ESPRESSO, mix(ESPRESSO, LAVENDER, .25))
    lanyard(); about(); tech(); projects(); buttons(); footer()
    section("section-connect.svg", "Connect With Me", "")
    section("section-projects.svg", "Featured Projects", "")
    if "--with-data" in sys.argv:
        data = json.loads((ROOT / "data" / "snapshot.json").read_text())
        for name in ("stats", "langs", "trophies", "activity"):
            save(f"{name}.svg", getattr(cards, name)(data))


if __name__ == "__main__":
    main()
