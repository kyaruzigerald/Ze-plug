from PIL import Image, ImageDraw, ImageFont
s = 1024
im = Image.new("RGB", (s, s), "#111111")
d = ImageDraw.Draw(im)
m = int(s * .06); d.ellipse([m, m, s - m, s - m], outline="#d97706", width=s // 40)
m2 = int(s * .12); d.ellipse([m2, m2, s - m2, s - m2], outline="#fbbf24", width=s // 128)
try:
    f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", int(s * .42))
except Exception:
    f = ImageFont.load_default(size=int(s * .42))
d.text((s / 2, s * .54), "ZE", font=f, fill="#fbbf24", anchor="mm")
im.save("assets/icon-only.png")
