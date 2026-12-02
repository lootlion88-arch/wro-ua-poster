"""WRO·UA poster: publishes due posts from queue/ via Telegram Bot API.
Post folder: queue/YYYYMMDD_HHMM_<channel>/ with text.txt and optional image.png/.jpg/.gif/.mp4
Time is Europe/Warsaw. Channel = username without @ (e.g. wro_ua_aktsii)."""
import time, os, json, shutil, pathlib, datetime, urllib.request, mimetypes, uuid
from zoneinfo import ZoneInfo
TOKEN = os.environ["BOT_TOKEN"]; API = f"https://api.telegram.org/bot{TOKEN}/"
now = datetime.datetime.now(ZoneInfo("Europe/Warsaw"))
Q, P = pathlib.Path("queue"), pathlib.Path("published")

def call(method, fields, file=None):
    b = uuid.uuid4().hex; body = b""
    for k, v in fields.items():
        body += f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode()
    if file:
        key, path = file
        ct = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
        body += f'--{b}\r\nContent-Disposition: form-data; name="{key}"; filename="{path.name}"\r\nContent-Type: {ct}\r\n\r\n'.encode() + path.read_bytes() + b"\r\n"
    body += f"--{b}--\r\n".encode()
    req = urllib.request.Request(API + method, body, {"Content-Type": f"multipart/form-data; boundary={b}"})
    try:
        return json.load(urllib.request.urlopen(req, timeout=60))
    except urllib.error.HTTPError as e:
        return json.load(e)
    except (urllib.error.URLError, OSError):
        time.sleep(10)
        try: return json.load(urllib.request.urlopen(req, timeout=60))
        except Exception as e: return {"ok": False, "retry": str(e)}

for d in sorted(p for p in Q.iterdir() if p.is_dir()):
    try:
        date, hm, ch = d.name.split("_", 2)
        due = datetime.datetime.strptime(date + hm, "%Y%m%d%H%M").replace(tzinfo=ZoneInfo("Europe/Warsaw"))
    except ValueError:
        print("skip bad name", d.name); continue
    if due > now: continue
    if (d / "card.json").exists() and not any(f.suffix.lower() in (".png",".jpg",".jpeg",".gif",".mp4") for f in d.iterdir()):
        import subprocess; subprocess.run(["python3", "tools/card.py", str(d)], check=False)
    text = (d / "text.txt").read_text("utf-8").strip() if (d / "text.txt").exists() else ""
    media = next((f for f in d.iterdir() if f.suffix.lower() in (".png", ".jpg", ".jpeg", ".gif", ".mp4")), None)
    chat = "@" + ch
    if media:
        kind = {"gif": ("sendAnimation", "animation"), "mp4": ("sendVideo", "video")}.get(media.suffix.lower()[1:], ("sendPhoto", "photo"))
        cap = text if len(text) <= 1024 else ""
        r = call(kind[0], {"chat_id": chat, "caption": cap}, (kind[1], media))
        if r.get("ok") and text and not cap:
            r = call("sendMessage", {"chat_id": chat, "text": text})
    else:
        r = call("sendMessage", {"chat_id": chat, "text": text})
    print(d.name, "OK" if r.get("ok") else r)
    if r.get("retry"): continue
    P.mkdir(exist_ok=True)
    shutil.move(str(d), str(P / (d.name if r.get("ok") else d.name + "_ERROR")))
