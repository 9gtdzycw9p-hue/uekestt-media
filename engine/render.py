"""Собирает ролик или картинку: python render.py 02 out.mp4 | out.png"""
import sys
number, out = sys.argv[1], sys.argv[2]
code = open("ten.py").read().split("test='test' in sys.argv;only=")[0]
exec(code)
table = {f"0{i}": (c, bl, title, f, i - 1) for i, ((n, c, bl, title, _), f) in enumerate(zip(P, [v1, v2, v3]), 1)}
for i, (n, c, cs, title, f) in enumerate(Q):
    table[n[:2]] = (c, [(10, 8, cs[0]), (92, 10, cs[1]), (90, 92, cs[2]), (8, 94, cs[3])], title, f, i + 5)
c, bl, title, fn, seed = table[number]
OLD = '<g fill="none" stroke="#fff" stroke-width="2.2"'
with sync_playwright() as p:
    b = p.chromium.launch()
    g = b.new_page(viewport={"width": W, "height": H})
    g.set_content(page(c, bl, title, "<g id=A></g>", seed).replace(OLD, OLD.replace("<g", "<g id=D")))
    g.evaluate("document.fonts.ready")
    def frame(t, kind="jpeg"):
        g.evaluate("([a,d])=>{document.getElementById('A').innerHTML=a;document.getElementById('D').setAttribute('transform',d)}",
                   [fn(t), f"translate({640+22*S(2*PI*t)} {480+16*math.cos(2*PI*t)}) scale(1.07) translate(-640 -480)"])
        return g.screenshot(type=kind, **({"quality": 92} if kind == "jpeg" else {}))
    if out.endswith(".png"):
        open(out, "wb").write(frame(0, "png"))
    else:
        q = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", "30", "-c:v", "mjpeg", "-i", "-",
            "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast",
            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
        for f in range(N):
            q.stdin.write(frame(f / N))
        q.stdin.close()
        if q.wait():
            sys.exit("ffmpeg failed")
