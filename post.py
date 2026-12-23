"""WRO·UA poster: publishes due posts from queue/ via Telegram Bot API.
Folder: queue/YYYYMMDD_HHMM_<channel>/ (Europe/Warsaw; channel = username without @)
  text.html   text with Telegram HTML (<b>, <i>, <a>, <pre>, <blockquote>)  — or text.txt (plain, old format)
  cover.json  living cover, rendered by tools/motion/cover.py → cover.mp4 (silent loop)
  cover.mp4 / *.gif  → animation;  video.mp4 → video with sound;  image.png/.jpg → photo;  card.json → old card (last resort)
  photos/*.jpg  2–10 pictures → album
  buttons.json  [[["Текст", "https://…"]], …]   rows of link buttons
  poll.json     {"question": "…", "options": ["…"], "correct": 0?, "explanation": "…"?}  sent right after the post
No media + a link in text.html → big link preview above the text (YouTube plays inside Telegram)."""
import time, os, json, shutil, pathlib, datetime, urllib.request, urllib.error, mimetypes, uuid, subprocess, sys
from zoneinfo import ZoneInfo
TOKEN = os.environ["BOT_TOKEN"]; API = os.environ.get("TG_API", "https://api.telegram.org") + f"/bot{TOKEN}/"
now = datetime.datetime.now(ZoneInfo("Europe/Warsaw"))
Q, P = pathlib.Path("queue"), pathlib.Path("published")

def call(method, fields, files=()):
    b = uuid.uuid4().hex; body = b""
    for k, v in fields.items():
        if isinstance(v, (dict, list)): v = json.dumps(v, ensure_ascii=False)
        body += f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode()
    for key, path in files:
        ct = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
        body += f'--{b}\r\nContent-Disposition: form-data; name="{key}"; filename="{path.name}"\r\nContent-Type: {ct}\r\n\r\n'.encode() + path.read_bytes() + b"\r\n"
    body += f"--{b}--\r\n".encode()
    req = urllib.request.Request(API + method, body, {"Content-Type": f"multipart/form-data; boundary={b}"})
    try:
        return json.load(urllib.request.urlopen(req, timeout=120))
    except urllib.error.HTTPError as e:
        return json.load(e)
    except (urllib.error.URLError, OSError):
        time.sleep(10)
        try: return json.load(urllib.request.urlopen(req, timeout=120))
        except Exception as e: return {"ok": False, "retry": str(e)}

IMG, ANY = (".png", ".jpg", ".jpeg"), (".png", ".jpg", ".jpeg", ".gif", ".mp4")
def find_media(d):
    fs = sorted(f for f in d.iterdir() if f.suffix.lower() in ANY and f.stem != "photo")
    order = lambda f: (0 if f.name == "video.mp4" else 1 if f.name == "cover.mp4" else 2 if f.suffix.lower() == ".mp4" else 3 if f.suffix.lower() == ".gif" else 4)
    return min(fs, key=order, default=None)

def publish(d, ch):
    if (d / "cover.json").exists() and not find_media(d):
        r = subprocess.run([sys.executable, "tools/motion/cover.py", str(d)], check=False)
        if r.returncode:
            print(d.name, "cover failed, using a photo or card")
            for leftover in ("cover.mp4", "_dl.img"): (d / leftover).unlink(missing_ok=True)
    album = sorted(f for f in (d / "photos").iterdir() if f.suffix.lower() in IMG)[:10] if (d / "photos").is_dir() else []
    if not album and not find_media(d):
        own = next((f for f in d.iterdir() if f.stem == "photo" and f.suffix.lower() in IMG), None)
        if own: shutil.copy(own, d / ("image" + own.suffix))
        elif (d / "card.json").exists(): subprocess.run([sys.executable, "tools/card.py", str(d)], check=False)
    html = (d / "text.html").exists(); src = d / ("text.html" if html else "text.txt")
    text = src.read_text("utf-8").strip() if src.exists() else ""
    ex = {"parse_mode": "HTML"} if html else {}
    kb = {}
    if (d / "buttons.json").exists():
        kb = {"reply_markup": {"inline_keyboard": [[{"text": t, "url": u} for t, u in row] for row in json.loads((d / "buttons.json").read_text("utf-8"))]}}
    media = find_media(d); chat = "@" + ch; limit = 1500 if html else 1024   # HTML tags and hidden links do not count for Telegram
    if 2 <= len(album) <= 10:
        items = [{"type": "photo", "media": f"attach://p{i}"} for i in range(len(album))]
        items[0].update({"caption": text, **ex}); r = call("sendMediaGroup", {"chat_id": chat, "media": items}, [(f"p{i}", f) for i, f in enumerate(album)])
    elif media:
        if media.suffix.lower() == ".gif" or media.name == "cover.mp4": m, key = "sendAnimation", "animation"
        elif media.suffix.lower() == ".mp4": m, key = "sendVideo", "video"
        else: m, key = "sendPhoto", "photo"
        cap = text if len(text) <= limit else ""
        f = {"chat_id": chat, "caption": cap, **ex, **(kb if cap else {})}
        if m == "sendVideo": f["supports_streaming"] = "true"
        r = call(m, f, [(key, media)])
        if r.get("ok") and text and not cap: r = call("sendMessage", {"chat_id": chat, "text": text, **ex, **kb})
    else:
        r = call("sendMessage", {"chat_id": chat, "text": text, **ex, **kb, "link_preview_options": {"prefer_large_media": True, "show_above_text": True}})
    if r.get("ok") and (d / "poll.json").exists():
        p = json.loads((d / "poll.json").read_text("utf-8"))
        f = {"chat_id": chat, "question": p["question"], "options": [{"text": o} for o in p["options"]], "is_anonymous": "true"}
        if "correct" in p: f.update({"type": "quiz", "correct_option_id": p["correct"], "explanation": p.get("explanation", "")})
        pr = call("sendPoll", f)
        if not pr.get("ok"): print(d.name, "poll failed", pr)
    return r

def main():
    for d in sorted(p for p in Q.iterdir() if p.is_dir()):
        try:
            date, hm, ch = d.name.split("_", 2)
            due = datetime.datetime.strptime(date + hm, "%Y%m%d%H%M").replace(tzinfo=ZoneInfo("Europe/Warsaw"))
        except ValueError:
            print("skip bad name", d.name); continue
        if due > now: continue
        try: r = publish(d, ch)
        except Exception as e: r = {"ok": False, "description": repr(e)}
        print(d.name, "OK" if r.get("ok") else r)
        if r.get("retry"): continue
        P.mkdir(exist_ok=True)
        for v in d.glob("*.mp4"):
            if (d / "cover.json").exists() and v.name == "cover.mp4": v.unlink()   # can be rendered again, keep the repo small
        shutil.move(str(d), str(P / (d.name if r.get("ok") else d.name + "_ERROR")))
main()
