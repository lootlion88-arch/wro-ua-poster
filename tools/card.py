"""Render a WRO·UA post card from card.json → image.png (1080x1080).
card.json: {"icon": "gift", "kicker": "БАТЬКИ", "title": ["Рядок 1", "рядок 2"],
            "rows": [["Велика строка", "дрібний підпис"], ...]}   (max 4 rows)
Channel colors come from the post folder name (…_<channel>)."""
import sys, json, html, subprocess, pathlib
HERE = pathlib.Path(__file__).parent
PAL = {  # bg, card, accent, default kicker
    "wro_ua": ("#16213A", "#1F2C4A", "#F2C14E", "ВРОЦЛАВ"),
    "wro_ua_robota": ("#0F3436", "#17474A", "#5DCAA5", "РОБОТА"),
    "wro_ua_novyny": ("#24252B", "#31323A", "#F0997B", "НОВИНИ"),
    "wro_ua_vidpochynok": ("#1C3324", "#25412F", "#A9CF6B", "ВІДПОЧИНОК"),
    "wro_ua_batky": ("#33223D", "#40304C", "#ED93B1", "БАТЬКИ"),
    "wro_ua_aktsii": ("#3A2A12", "#4A3818", "#F2C14E", "АКЦІЇ"),
    "wro_ua_ai": ("#12263A", "#1B3550", "#7FB8F0", "AI & TECH"),
}
W = H = 1080
def icon(name, x, y, size, color):
    p = HERE / "icons" / f"{name}.svg"
    if not p.exists(): p = HERE / "icons" / "star.svg"
    body = p.read_text().split(">", 1)[1].rsplit("</svg>", 1)[0]
    return (f'<g transform="translate({x},{y}) scale({size/24})" fill="none" stroke="{color}" stroke-width="1.7" '
            f'stroke-linecap="round" stroke-linejoin="round">{body}</g>')
def render(post_dir):
    d = pathlib.Path(post_dir); spec = json.loads((d / "card.json").read_text("utf-8"))
    ch = d.name.split("_", 2)[2]; bg, cb, acc, kick = PAL.get(ch, PAL["wro_ua"])
    e = html.escape; p = [f'<rect width="{W}" height="{H}" fill="{bg}"/>', icon(spec.get("icon", "star"), 80, 80, 72, acc),
        f'<text x="176" y="112" font-family="Inter" font-weight="600" font-size="30" fill="{acc}" letter-spacing="3">{e(spec.get("kicker", kick))}</text>',
        f'<text x="176" y="150" font-family="Montserrat" font-weight="800" font-size="26" fill="#C9D1E0">WRO<tspan fill="{acc}">·</tspan>UA</text>']
    title = spec["title"][:2]
    for i, t in enumerate(title):
        size = 64 if len(t) <= 24 else 52
        p.append(f'<text x="80" y="{270+i*74}" font-family="Montserrat" font-weight="800" font-size="{size}" fill="{"#FFFFFF" if i == 0 else acc}">{e(t)}</text>')
    y = 270 + len(title) * 74 + 40
    for row in spec.get("rows", [])[:4]:
        big, small = (row + [""])[:2]; h = 116 if small else 84
        p.append(f'<rect x="60" y="{y}" width="{W-120}" height="{h}" rx="18" fill="{cb}"/>')
        p.append(f'<text x="96" y="{y+50}" font-family="Montserrat" font-weight="700" font-size="{34 if len(big)<=40 else 28}" fill="#FFFFFF">{e(big)}</text>')
        if small: p.append(f'<text x="96" y="{y+90}" font-family="Inter" font-size="26" fill="#C9D1E0">{e(small)}</text>')
        y += h + 14
    p.append(f'<text x="540" y="1030" text-anchor="middle" font-family="Inter" font-weight="600" font-size="30" fill="{acc}">t.me/{ch}</text>')
    svg = d / "card.svg"
    svg.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}">{"".join(p)}</svg>', "utf-8")
    subprocess.run(["rsvg-convert", str(svg), "-o", str(d / "image.png")], check=True); svg.unlink()
if __name__ == "__main__":
    for a in sys.argv[1:]: render(a)
