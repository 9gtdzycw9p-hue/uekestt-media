"""Собирает ролик или картинку: python render.py 02 out.mp4 | out.png [момент]"""
import base64
import glob
import sys
number, out = sys.argv[1], sys.argv[2]
code = open("ten.py").read().split("test='test' in sys.argv;only=")[0]
exec(code)
PROOF = {}
table = {f"0{i}": (c, bl, title, f, i - 1) for i, ((n, c, bl, title, _), f) in enumerate(zip(P, [v1, v2, v3]), 1)}
for i, (n, c, cs, title, f) in enumerate(Q):
    table[n[:2]] = (c, [(10, 8, cs[0]), (92, 10, cs[1]), (90, 92, cs[2]), (8, 94, cs[3])], title, f, i + 5)
for extra in sorted(glob.glob("scenes_*.py")):
    exec(open(extra).read())
c, bl, title, fn, seed = table[number]
OLD = '<g fill="none" stroke="#fff" stroke-width="2.2"'


def capture(browser, url, selector, limit):
    """Снимает первоисточник как есть; limit обрезает длинный пост снизу."""
    local = os.environ.get("PROOF_FILE")
    if local:
        data = open(local, "rb").read()
    else:
        tab = browser.new_page(viewport={"width": 600, "height": 900}, device_scale_factor=2)
        tab.goto(url, wait_until="networkidle", timeout=45000)
        tab.wait_for_timeout(2500)
        if selector == "window":
            data = tab.screenshot(clip={"x": 0, "y": limit[0], "width": 600, "height": limit[1]})
        else:
            data = tab.locator(selector).first.screenshot(timeout=15000)
        tab.close()
    import struct
    size = struct.unpack(">II", data[16:24])
    if isinstance(limit, int) and limit:
        shown = (size[0], min(size[1], limit * 2))
    else:
        shown = size
    return "data:image/png;base64," + base64.b64encode(data).decode(), size, shown


def proof_layer(t, image, size, shown, label):
    k = ease(cl((t - .40) / .07)) * (1 - ease(cl((t - .94) / .06)))
    if k <= 0:
        return ""
    scale = min(940 / shown[0], 540 / shown[1])
    w_, h_ = shown[0] * scale, shown[1] * scale
    x, y = 640 - w_ / 2, 385 - h_ / 2 + 760 * (1 - k)
    pill = 70 + 19 * len(label)
    return (f'<defs><linearGradient id="dim" x2="0" y2="1"><stop offset=".8" stop-color="{c}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></linearGradient></defs><rect width="1280" height="740" fill="url(#dim)" opacity="{.72 * k}"/><defs><clipPath id="prf"><rect x="{x}" y="{y}" width="{w_}" height="{h_}" rx="30"/></clipPath></defs>'
            f'<g filter="url(#sh)"><rect x="{x - 9}" y="{y - 9}" width="{w_ + 18}" height="{h_ + 18}" rx="38" fill="#fff"/></g><g clip-path="url(#prf)"><use href="#PIC" transform="translate({x} {y}) scale({scale})"/></g>'
            + at(640, 62 - 160 * (1 - k), G_(rr(-pill / 2, -33, pill, 66, 33, "#fff")) + txt(0, 12, label, 34, "#22345c", "middle", 700)))


with sync_playwright() as p:
    b = p.chromium.launch()
    proof = None
    if number in PROOF and out.endswith(".mp4"):
        url, selector, limit, label = PROOF[number]
        try:
            proof = (*capture(b, url, selector, limit), label)
            print("::notice::Пруф снят:", number, proof[1], flush=True)
        except Exception as error:
            print("::warning::Пруф не снялся:", number, type(error).__name__, str(error)[:200].replace("\n", " "), flush=True)
    g = b.new_page(viewport={"width": W, "height": H})
    g.set_content(page(c, bl, title, "<g id=A></g>", seed).replace(OLD, OLD.replace("<g", "<g id=D")))
    if proof:
        g.evaluate("""([src,w,h])=>{const d=document.createElementNS('http://www.w3.org/2000/svg','defs');
            d.innerHTML=`<image id="PIC" href="${src}" width="${w}" height="${h}"/>`;document.querySelector('svg').appendChild(d)}""", [proof[0], *proof[1]])
    g.evaluate("document.fonts.ready")
    def frame(t, kind="jpeg"):
        art = fn(t) + (proof_layer(t, *proof) if proof else "")
        g.evaluate("([a,d])=>{document.getElementById('A').innerHTML=a;document.getElementById('D').setAttribute('transform',d)}",
                   [art, f"translate({640+22*S(2*PI*t)} {480+16*math.cos(2*PI*t)}) scale(1.07) translate(-640 -480)"])
        return g.screenshot(type=kind, **({"quality": 92} if kind == "jpeg" else {}))
    if out.endswith(".png"):
        open(out, "wb").write(frame(float(sys.argv[3]) if len(sys.argv) > 3 else 0, "png"))
    elif len(sys.argv) > 3:
        open(out + ".png", "wb").write(frame(float(sys.argv[3]), "png"))
    else:
        total = 240 if proof else N
        q = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", "30", "-c:v", "mjpeg", "-i", "-",
            "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast",
            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
        for f in range(total):
            q.stdin.write(frame(f / total))
        q.stdin.close()
        if q.wait():
            sys.exit("ffmpeg failed")
