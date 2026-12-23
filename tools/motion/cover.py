"""Living cover from cover.json → cover.mp4 (6 s loop) for a queue folder.
cover.json: {"photo": "<key from photos.json | exact Wikimedia Commons file name>", "credit": "Author / CC BY 4.0",
             "effect": "snow|fog|steam|water|none", "place": "bottom|top", "title": ["Рядок 1", "рядок 2"], "sub": "дрібний рядок"}
A local photo.jpg / photo.png in the folder wins over "photo"."""
import sys, json, pathlib, urllib.request, urllib.parse
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from kit import *
import kit
CH = {"wro_ua": ("Вроцлав", YEL), "wro_ua_robota": ("Робота", (93, 220, 175)), "wro_ua_novyny": ("Новини", (255, 150, 110)), "wro_ua_vidpochynok": ("Відпочинок", (170, 220, 110)),
      "wro_ua_batky": ("Батьки", (255, 150, 185)), "wro_ua_aktsii": ("Акції", YEL), "wro_ua_ai": ("AI & Tech", (127, 184, 240))}
def get_photo(d, spec):
    for n in ("photo.jpg", "photo.jpeg", "photo.png"):
        if (d / n).exists(): return d / n, spec.get("credit", "")
    lib = json.loads((pathlib.Path(__file__).parent / "photos.json").read_text("utf-8")); name, credit = lib.get(spec["photo"], [spec["photo"], spec.get("credit", "")])
    if not credit: raise SystemExit("photo from Commons needs credit")
    url = "https://commons.wikimedia.org/wiki/Special:FilePath/" + urllib.parse.quote(name) + "?width=1920"
    req = urllib.request.Request(url, headers={"User-Agent": "WRO-UA-poster/1.0 (wrouateam@gmail.com)"}); out = d / "_dl.img"; out.write_bytes(urllib.request.urlopen(req, timeout=60).read()); return out, credit
def build(d):
    d = pathlib.Path(d); spec = json.loads((d / "cover.json").read_text("utf-8")); name, col = CH.get(d.name.split("_", 2)[2], CH["wro_ua"])
    src, credit = get_photo(d, spec); eff = spec.get("effect", "none"); top = spec.get("place", "bottom") == "top"
    im = photo(src, 1.08); (d / "_dl.img").unlink(missing_ok=True); h, w = im.shape[:2]; g = grad(.8, .45, (.45, .6)) if top else grad(.55, .85, (.22, .45))
    t = Layer(); brand(t, name, col, credit=("фото: " + credit) if credit else ""); ti = spec["title"][:2]
    sizes = [fit(x, "black", 130, 950).size for x in ti]; sub = spec.get("sub", ""); y = 84 if top else 1262 - (64 if sub else 0) - sum(int(s * 1.0) for s in sizes)
    for i, (x, s) in enumerate(zip(ti, sizes)): y += int(s * (1.12 if top else 1.0)); t.text((60, y), x, size=s, fill=WHITE if i == 0 else YEL)
    if sub: t.text((64, y + 66), sub, "bold", 46)
    t.bake(); sn = Snow(150, 4, 6); f, f2 = fog(3), fog(4); yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    def fr(u):
        a = im
        if eff in ("water", "steam"):
            k = 1 if eff == "water" else .6; a = cv2.remap(im, xx + k * (6 * np.sin(yy / 46 + TAU * u * 2) + 3 * np.sin(xx / 70 - TAU * u)), yy + k * 5 * np.sin(xx / 52 + TAU * u * 2), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        a = cam(a, u, .07)
        if eff == "fog": a = addfog(a, f, u, None, .3)
        if eff == "steam": a = addfog(addfog(a, f, u, None, .34, 2), f2, u, None, .2, 2, -1)
        a = mul(a, g); a = sn.draw(a, u, .7) if eff == "snow" else a; return paste(a, t)
    kit.render(fr, d / "cover.mp4", 6)
if __name__ == "__main__":
    for a in sys.argv[1:]: build(a)
