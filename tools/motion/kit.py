"""WRO·UA motion kit: living covers for Telegram (1080x1350, 30 fps, seamless loop, no sound).
Rule: frame 0 is a finished picture (Telegram shows it as the preview)."""
import math, pathlib, subprocess
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
W, H, FPS = 1080, 1350, 30
FONTS = pathlib.Path(__file__).resolve().parent.parent / "fonts"
F = {"black": "InterDisplay-Black.otf", "bold": "InterDisplay-ExtraBold.otf", "semi": "Inter-SemiBold.otf", "reg": "Inter-Regular.otf"}
YEL, WHITE, NAVY = (255, 213, 0), (244, 246, 250), (9, 14, 30)
TAU = 2 * math.pi
def font(kind, size): return ImageFont.truetype(str(FONTS / F[kind]), int(size))
def fit(text, kind, size, maxw):
    while font(kind, size).getlength(text) > maxw and size > 20: size -= 2
    return font(kind, size)
class Layer:
    """RGBA layer drawn once with PIL, pasted fast on BGR frames."""
    def __init__(s, w=W, h=H): s.im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); s.d = ImageDraw.Draw(s.im); s.c = None
    def text(s, xy, t, kind="black", size=80, fill=WHITE, maxw=940, anchor="ls"):
        f = fit(t, kind, size, maxw); s.d.text(xy, t, font=f, fill=tuple(fill), anchor=anchor); return f.getlength(t)
    def rr(s, box, r, fill): s.d.rounded_rectangle(box, r, fill=tuple(fill))
    def bake(s):
        a = np.asarray(s.im); al = a[..., 3]; ys, xs = np.where(al > 0)
        if len(ys) == 0: s.c = None; return s
        y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
        al = a[y0:y1, x0:x1, 3:4].astype(np.uint16); s.c = (x0, y0, (a[y0:y1, x0:x1, 2::-1].astype(np.uint16) * al), al); return s
def paste(fr, layer, dx=0, dy=0, op=1.0):
    if layer.c is None: layer.bake()
    if layer.c is None or op <= 0: return fr
    x, y, rgb, al = layer.c; x += int(round(dx)); y += int(round(dy)); h, w = al.shape[:2]
    X0, Y0, X1, Y1 = max(0, x), max(0, y), min(fr.shape[1], x + w), min(fr.shape[0], y + h)
    if X0 >= X1 or Y0 >= Y1: return fr
    sl = (slice(Y0 - y, Y1 - y), slice(X0 - x, X1 - x)); k = int(op * 256); roi = fr[Y0:Y1, X0:X1].astype(np.uint32)
    fr[Y0:Y1, X0:X1] = ((roi * (255 * 256 - al[sl].astype(np.uint32) * k) + rgb[sl].astype(np.uint32) * k) // (255 * 256)).astype(np.uint8); return fr
def photo(path, over=1.08):
    im = cv2.imread(str(path)); s = max(W * over / im.shape[1], H * over / im.shape[0])
    im = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC)
    y, x = (im.shape[0] - int(H * over)) // 2, (im.shape[1] - int(W * over)) // 2
    return im[max(0, y):, max(0, x):][:int(H * over), :int(W * over)]
def cam(im, u, zoom=.05, px=0, py=0, focus=(.5, .5)):
    """Breathing camera: returns to the same place at u=1."""
    p = (1 - math.cos(TAU * u)) / 2; h, w = im.shape[:2]; k = (h / H) * (1 - zoom * p); cw, ch = W * k, H * k
    x = (w - cw) * focus[0] + px * math.sin(TAU * u); y = (h - ch) * focus[1] + py * math.sin(TAU * u)
    x, y = min(max(x, 0), w - cw), min(max(y, 0), h - ch)
    M = np.float32([[W / cw, 0, -x * W / cw], [0, H / ch, -y * H / ch]])
    return cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
def grad(top=0, bot=0, mid=(.35, .55)):
    """Darkening mask (uint8, 3ch) for readable text: multiply with the frame."""
    y = np.linspace(0, 1, H, dtype=np.float32); m = np.ones(H, np.float32)
    m *= 1 - top * np.clip((mid[0] - y) / mid[0], 0, 1) ** .7; m *= 1 - bot * np.clip((y - mid[1]) / (1 - mid[1]), 0, 1) ** .7
    return cv2.merge([np.repeat((m * 255).astype(np.uint8)[:, None], W, 1)] * 3)
def mul(fr, m): return cv2.multiply(fr, m, scale=1 / 255)
class Snow:
    def __init__(s, n=170, seed=1, big=6): 
        r = np.random.default_rng(seed); z = r.random(n) ** 2
        s.x, s.y, s.z = r.random(n) * W, r.random(n) * H, z; s.v = 1 + (z * 2.4).astype(int); s.ph = r.random(n) * TAU; s.r = 1.4 + z * big
    def draw(s, fr, u, op=.8):
        lay = np.zeros((H // 2, W // 2), np.uint8)
        for x, y, z, v, ph, r in zip(s.x, s.y, s.z, s.v, s.ph, s.r):
            yy = (y + u * v * (H + 60)) % (H + 60) - 30; xx = x + math.sin(TAU * u * 2 + ph) * (8 + 20 * z)
            cv2.circle(lay, (int(xx * 8), int(yy * 8)), int(r * 8), int(120 + 135 * (1 - z * .4)), -1, cv2.LINE_AA, 4)
        lay = cv2.GaussianBlur(lay, (0, 0), 1.1); lay = cv2.resize(lay, (W, H)); lay = cv2.convertScaleAbs(lay, alpha=op)
        return cv2.add(fr, cv2.merge([lay] * 3))
def fog(seed, scale=5):
    """Horizontally tileable soft noise, 2W wide."""
    r = np.random.default_rng(seed); n = np.zeros((H // 4, W // 4), np.float32)
    for k in range(scale):
        g = r.random((3 * 2 ** k + 1, 3 * 2 ** k)).astype(np.float32); g = np.hstack([g, g, g]); g = cv2.resize(g, (3 * W // 4, H // 4), interpolation=cv2.INTER_CUBIC)[:, W // 4:W // 2]; n += g / 2 ** k
    n = np.clip((n - n.min()) / (n.max() - n.min()) * 1.7 - .6, 0, 1); n = (n * 255).astype(np.uint8); return np.vstack([n, n[::-1]])  # tiles vertically too
def addfog(fr, f, u, mask=None, op=.35, dy=0, turns=1):
    g = np.roll(f, int(turns * u * f.shape[1]), 1)
    if dy: g = np.roll(g, int(dy * u * f.shape[0]), 0)
    g = cv2.resize(g[:H // 4], (W, H))
    if mask is not None: g = cv2.multiply(g, mask, scale=1 / 255)
    return cv2.add(fr, cv2.merge([cv2.convertScaleAbs(g, alpha=op)] * 3))
def glow(fr, x, y, r, col, op):
    if op <= 0: return fr
    x, y, r = int(x), int(y), int(r); X0, Y0, X1, Y1 = max(0, x - r), max(0, y - r), min(W, x + r), min(H, y + r)
    if X0 >= X1 or Y0 >= Y1: return fr
    yy, xx = np.mgrid[Y0:Y1, X0:X1]; g = np.clip(1 - np.hypot(xx - x, yy - y) / r, 0, 1) ** 2.4 * op
    add = (g[..., None] * np.array(col[::-1], np.float32)).astype(np.uint8); fr[Y0:Y1, X0:X1] = cv2.add(fr[Y0:Y1, X0:X1], add); return fr
def ease(x): x = min(max(x, 0), 1); return x * x * (3 - 2 * x)
def pop(x):
    x = min(max(x, 0), 1); return 1 + 2.2 * (x - 1) ** 3 + 1.2 * (x - 1) ** 2
def brand(l, name, col=YEL, y=84, credit="", dark=False):
    c = (20, 22, 30) if dark else WHITE; w = l.text((64, y), "WRO·UA", "black", 34, col); l.text((64 + w + 18, y), name, "semi", 30, c)
    if credit: l.text((W - 40, H - 28), credit, "reg", 19, (*c, 170), anchor="rs")
def render(frame, out, sec=6):
    n = int(sec * FPS)
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-maxrate", "5M", "-bufsize", "8M", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(out)], stdin=subprocess.PIPE)
    for i in range(n): p.stdin.write(np.ascontiguousarray(frame(i / n)).tobytes())
    p.stdin.close(); assert p.wait() == 0
