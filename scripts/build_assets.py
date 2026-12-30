"""Builds the project cards, menu buttons and achievement pop-ups in assets/.

Edit the text below, then run: python scripts/build_assets.py
"""
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
FONT = "font-family=\"'Courier New', monospace\" font-weight=\"700\""

# 12x12 pixel icons. Each letter is a colour in the icon's palette; "." is empty.
ICONS = {
    "car": ({"r": "#E24B2E", "d": "#8A2B18", "w": "#9FD3E8", "k": "#15151A", "g": "#B8B8C0", "y": "#FFD84D"}, [
        "............", "............", "...rrrrr....", "..rwwrwwr...", "..rwwrwwr...", ".rrrrrrrrrr.",
        "yrrrrrrrrrrr", "drrrrrrrrrrd", "dkkkdddkkkdd", ".kgk...kgk..", ".kkk...kkk..", "............"]),
    "eye": ({"w": "#E8E8F0", "t": "#5DB8A0", "d": "#2A6B58", "k": "#0C0C10", "s": "#FFFFFF"}, [
        "............", "............", "...dddddd...", "..dwwwwwwd..", ".dwwttttwwd.", "dwwttkkttwwd",
        "dwwttkkttwwd", ".dwwttttwwd.", "..dwwwwwwd..", "...dddddd...", "............", "............"]),
    "gauge": ({"p": "#7F77DD", "d": "#3C3489", "w": "#E8E8F0", "r": "#E24B2E", "k": "#15151A"}, [
        "............", "....pppp....", "..ppddddpp..", ".pdwddddwdp.", ".pdddddrddp.", "pddddddrdddp",
        "pwddddrddddw", "pdddddrddddp", "pddddwwddddp", ".pdddwwdddp.", ".pppppppppp.", "............"]),
    "card": ({"b": "#3F8ADD", "d": "#184F8A", "y": "#FFD84D", "o": "#C98A1B", "w": "#E8E8F0"}, [
        "............", "............", ".bbbbbbbbbb.", "bbbbbbbbbbbb", "dddddddddddd", "bbbbbbbbbbbb",
        "byyobbbbbbbb", "byyobbbbbbbb", "bbbbbbbwwwwb", "bbbbbbbbbbbb", ".bbbbbbbbbb.", "............"]),
    "coil": ({"y": "#FFD84D", "o": "#E0A030", "d": "#7A5210", "g": "#B8B8C0", "s": "#6E6E78"}, [
        "gggggggggggg", "ssssssssssss", ".......yy...", ".....yyooy..", "....y....oy.", "....oyyyyyd.",
        "...yyood....", "..y....oy...", "..oyyyyyd...", ".yyood......", ".y...oy.....", ".oyyyyd....."]),
    "chest": ({"b": "#9C6B32", "d": "#5C3D1A", "k": "#2B1B0A", "y": "#FFD84D", "w": "#E8E8F0"}, [
        "............", ".kkkkkkkkkk.", "kbbbbbbbbbbk", "kbbbbbbbbbbk", "kddddyyddddk", "kkkkkywkkkkk",
        "kbbbbyybbbbk", "kbbbbbbbbbbk", "kbbbbbbbbbbk", "kddddddddddk", ".kkkkkkkkkk.", "............"]),
    "silver": ({"r": "#C0392B", "b": "#3F8ADD", "m": "#C9CDD6", "h": "#FFFFFF", "d": "#7F8592"}, [
        "..rr....bb..", "..rrr..bbb..", "...rrrbbb...", "....rrbb....", "....mmmm....", "..mmmmmmmm..",
        "..mmhhhhmd..", ".mmhmmmmdmd.", ".mmhmmmmdmd.", "..mmddddmd..", "..mmmmmmdd..", "....dddd...."]),
    "trophy": ({"y": "#FFD84D", "h": "#FFF3B0", "o": "#C98A1B", "b": "#6B4E2E", "k": "#3C2B18"}, [
        "............", "..yyyyyyyo..", "yyyhyyyyoyyo", "y.yhyyyyo.yo", "y.yhyyyyo.yo", ".yyhyyyyoyo.",
        "...yyyyyo...", "....yyyo....", ".....yo.....", ".....yo.....", "...bbbbbb...", "..kkkkkkkk.."]),
}

CARDS = [
    ("chip", "coil", "#E0A030", "VISION-BASED CHIP DETECTION", ["Finds metal chips in lathe video and", "labels their shape. No neural nets."],
     "Mask overlap up from 0.06 to 0.17", "PYTHON / OPENCV / SKIMAGE"),
    ("imu", "car", "#E24B2E", "IMU VEHICLE DYNAMICS SYSTEM", ["Custom ESP32 board and dashboard for", "vehicle handling tests to ISO 4138."],
     "Within 0.01% on a simulated test", "C++ / PYTHON / KICAD"),
    ("iris", "eye", "#5DB8A0", "EE6555 IRIS RECOGNITION", ["Complex-valued neural network that", "identifies people by their iris."],
     "200 identities, 717K parameters", "PYTORCH / OPENCV"),
    ("behaviour", "gauge", "#7F77DD", "ML VEHICLE BEHAVIOUR ESTIMATOR", ["Predicts how far a vehicle rolls in", "a turn, from its design specs."],
     "R2 of 0.76 on unseen vehicles", "PYTHON / SKLEARN"),
    ("amex", "card", "#3F8ADD", "OFFER CLICK-THROUGH RANKING", ["Ranks card offers for each customer.", "Built for the AMEX Campus Challenge."],
     "Trained on 770K+ offer views", "LIGHTGBM / PANDAS"),
    ("more", "chest", "#9C6B32", "OPEN THE CHEST", ["See every repository, including", "smaller builds and coursework."],
     "Browse all projects", "GITHUB.COM/KANAK1506"),
]

MENU = [("about", "ABOUT"), ("tech", "TECH STACK"), ("projects", "PROJECTS"), ("achievements", "ACHIEVEMENTS"), ("contact", "CONTACT")]

ACHIEVEMENTS = [
    ("formula", "trophy", "FIRST PLACE", "FORMULA IMPERIAL 2024, NOIDA",
     ["Overall winners in the EV category", "With IITK Motorsports (Formula Student)"]),
    ("swimming", "silver", "TEAM CAPTAIN", "INTER IIT SWIMMING, 2023-2026",
     ["8 medals: 2 silver, 6 bronze", "Captain of the women's team in 2025"]),
]


def icon(name, x, y, px):
    colours, rows = ICONS[name]
    out = []
    for r, row in enumerate(rows):
        c = 0
        while c < len(row):
            n = 1
            while c + n < len(row) and row[c + n] == row[c]:
                n += 1
            if row[c] != ".":
                out.append(f'<rect x="{x + c * px}" y="{y + r * px}" width="{n * px}" height="{px}" fill="{colours[row[c]]}"/>')
            c += n
    return "".join(out)


def text(x, y, size, fill, value, spacing=0, extra=""):
    return f'<text x="{x}" y="{y}" {FONT} font-size="{size}" letter-spacing="{spacing}" fill="{fill}" {extra}>{escape(value)}</text>'


def svg(w, h, label, body):
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" '
            f'shape-rendering="crispEdges" role="img" aria-label="{escape(label, quote=True)}">\n{body}\n</svg>\n')


def card(i, slug, ic, accent, title, lines, result, tags):
    w, h, d = 640, 250, i * 0.5
    b = [f'<rect width="{w}" height="{h}" fill="#6B4E2E"/>',
         f'<rect width="{w}" height="7" fill="#7E5E3A"/><rect width="7" height="{h}" fill="#7E5E3A"/>',
         f'<rect y="{h-7}" width="{w}" height="7" fill="#4E3820"/><rect x="{w-7}" width="7" height="{h}" fill="#4E3820"/>',
         f'<rect x="14" y="14" width="{w-28}" height="{h-28}" fill="#15151A"/><rect x="14" y="14" width="{w-28}" height="4" fill="#0C0C10"/><rect x="14" y="14" width="4" height="{h-28}" fill="#0C0C10"/>',
         # item slot with a soft pulse in the project's colour
         '<rect x="32" y="44" width="96" height="96" fill="#3A3A40"/>',
         f'<rect x="38" y="50" width="84" height="84" fill="{accent}" opacity="0.12"><animate attributeName="opacity" values="0.08;0.32;0.08" dur="3s" begin="{d}s" repeatCount="indefinite"/></rect>',
         '<rect x="32" y="44" width="96" height="6" fill="#26262B"/><rect x="32" y="44" width="6" height="96" fill="#26262B"/><rect x="32" y="134" width="96" height="6" fill="#55555C"/><rect x="122" y="44" width="6" height="96" fill="#55555C"/>',
         f'<g>{icon(ic, 44, 56, 6)}<animateTransform attributeName="transform" type="translate" values="0,0;0,-3;0,0" keyTimes="0;0.5;1" calcMode="discrete" dur="1.8s" begin="{d}s" repeatCount="indefinite"/></g>',
         text(148, 64, 21, "#FFD84D", title, 1), text(148, 97, 18, "#C8C8D0", lines[0]), text(148, 121, 18, "#C8C8D0", lines[1]),
         f'<rect x="148" y="140" width="470" height="36" fill="#22301C"/><rect x="148" y="140" width="5" height="36" fill="#63A83C"/>',
         text(164, 164, 18, "#F4E9D0", result), text(148, 208, 15, "#7FDB7F", tags, 2)]
    return svg(w, h, f"{title}. {' '.join(lines)} {result}.", "\n".join(b))


def button(label):
    w = len(label) * 14 + 44
    b = [f'<rect width="{w}" height="48" fill="#000"/><rect x="2" y="2" width="{w-4}" height="44" fill="#4A4A52"/>',
         f'<rect x="2" y="2" width="{w-4}" height="4" fill="#6E6E78"/><rect x="2" y="2" width="4" height="44" fill="#6E6E78"/>',
         f'<rect x="2" y="42" width="{w-4}" height="4" fill="#2E2E34"/><rect x="{w-6}" y="2" width="4" height="44" fill="#2E2E34"/>',
         text(w / 2 + 2, 32, 19, "#1A1A1E", label, 2, 'text-anchor="middle"'), text(w / 2 + 1, 31, 19, "#E8E8F0", label, 2, 'text-anchor="middle"')]
    return svg(w, 48, label.title(), "".join(b))


def toast(i, ic, label, title, lines):
    w, h, d = 640, 96 + 24 * len(lines), i * 1.2
    b = [f'<rect width="{w}" height="{h}" fill="#000"/><rect x="4" y="4" width="{w-8}" height="{h-8}" fill="#212126"/>',
         f'<rect x="4" y="4" width="{w-8}" height="4" fill="#55555C"/><rect x="4" y="4" width="4" height="{h-8}" fill="#55555C"/>',
         '<rect x="20" y="20" width="80" height="80" fill="#3A3A40"/><rect x="20" y="20" width="80" height="4" fill="#26262B"/><rect x="20" y="20" width="4" height="80" fill="#26262B"/>',
         icon(ic, 24, 24, 6),
         text(118, 40, 15, "#7FDB7F", label, 2), text(118, 68, 21, "#FFD84D", title, 1), *[text(118, 96 + 24 * n, 17, "#C8C8D0", l) for n, l in enumerate(lines)],
         f'<rect x="-60" y="4" width="40" height="{h-8}" fill="#FFFFFF" opacity="0.10"><animate attributeName="x" values="-60;{w};{w}" keyTimes="0;0.2;1" dur="7s" begin="{d}s" repeatCount="indefinite"/></rect>']
    return svg(w, h, f"{label.capitalize()}: {title}. {'. '.join(lines)}", "\n".join(b))


def header(label):
    src = (OUT / "mc-header-projects-night.svg").read_text(encoding="utf-8")
    return src.replace("FEATURED PROJECTS", label)


def main():
    files = {f"mc-item-{c[0]}.svg": card(i, *c) for i, c in enumerate(CARDS)}
    files.update({f"mc-menu-{s}.svg": button(l) for s, l in MENU})
    files.update({f"mc-ach-{a[0]}.svg": toast(i, *a[1:]) for i, a in enumerate(ACHIEVEMENTS)})
    files["mc-header-achievements-night.svg"] = header("ACHIEVEMENTS")
    for name, body in files.items():
        (OUT / name).write_text(body, encoding="utf-8")
    print(f"Wrote {len(files)} files to {OUT}")


if __name__ == "__main__":
    main()
