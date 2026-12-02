import time, os, json, urllib.request
T = os.environ["BOT_TOKEN"]; API = f"https://api.telegram.org/bot{T}/"
def get(m, **p):
    q = "&".join(f"{k}={v}" for k, v in p.items())
    try: return json.load(urllib.request.urlopen(API + m + "?" + q, timeout=30))
    except (urllib.error.URLError, OSError):
        time.sleep(5); return json.load(urllib.request.urlopen(API + m + "?" + q, timeout=30))
    except urllib.error.HTTPError as e: return json.load(e)
me = get("getMe")["result"]; print("BOT", me["username"])
for ch in ["wro_ua","wro_ua_robota","wro_ua_novyny","wro_ua_vidpochynok","wro_ua_batky","wro_ua_aktsii","wro_ua_ai"]:
    r = get("getChatMember", chat_id="@"+ch, user_id=me["id"])
    res = r.get("result", {})
    c=get("getChatMemberCount", chat_id="@"+ch).get("result"); print(ch, "subs=",c, res.get("status", r.get("description")), "can_post=", res.get("can_post_messages"))
