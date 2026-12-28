import json, os, re
from PIL import Image, ImageDraw, ImageFont

F = "/home/claude/reels/fonts/"
W, H = 1080, 1920
OR = (226, 71, 31)
INK = (27, 27, 23)
PAPER = (237, 232, 225)

def archivo(size, weight="Bold"):
    f = ImageFont.truetype(F + "Archivo%5Bwdth,wght%5D.ttf", size)
    try:
        f.set_variation_by_name(weight)
    except Exception:
        pass
    return f

def wrap(draw, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

CTA = {
    "EQ": ("Treinamento de atendimento e vendas dentro da sua empresa, fechado para a sua equipe.", "Mande EQUIPE no direct"),
    "LI": ("Workshop in-company para líderes: do líder gargalo ao líder que desenvolve a equipe.", "Mande LÍDER no direct"),
}


def build(cid, words, label, hook, cta, out, cap_y=1300, fix=None, title_y=150):
    import os, re, json
    d = os.path.join(out, cid); os.makedirs(d, exist_ok=True)
    words = [list(w) for w in words]
    for k, v in (fix or {}).items():
        for w in words:
            if w[2] == k: w[2] = v
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    box = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(box).rounded_rectangle([40, title_y, 1040, title_y + 270], radius=22, fill=(20, 20, 17, 235))
    im.alpha_composite(box)
    dr = ImageDraw.Draw(im)
    dr.text((80, title_y + 30), label, font=archivo(28, "SemiBold"), fill=OR + (255,))
    f = archivo(64, "Bold")
    for k, line in enumerate(hook):
        dr.text((80, title_y + 75 + 80 * k), line, font=f, fill=((255, 255, 255, 255) if k == 0 else OR + (255,)))
    im.save(f"{d}/title.png")
    chunks, cur = [], []
    for i, w in enumerate(words):
        cur.append(w)
        txt = " ".join(x[2] for x in cur)
        nxt = words[i + 1] if i + 1 < len(words) else None
        gap = (nxt[0] - w[1]) if nxt else 9
        if len(txt) >= 26 or gap > 0.5 or (re.search(r"[.?!,:]$", w[2]) and len(txt) > 12) or not nxt:
            chunks.append(cur); cur = []
    cf = archivo(60, "Bold")
    Image.new("RGBA", (W, H), (0, 0, 0, 0)).save(f"{d}/blank.png")
    lines = ["ffconcat version 1.0"]; t = 0.0
    for n, c in enumerate(chunks):
        s0, e = c[0][0], c[-1][1]
        nxt_s = chunks[n + 1][0][0] if n + 1 < len(chunks) else e + 0.4
        e = min(max(e + 0.15, s0 + 0.6), nxt_s)
        if s0 > t + 0.01: lines += ["file blank.png", f"duration {s0 - t:.3f}"]
        img = Image.new("RGBA", (W, H), (0, 0, 0, 0)); di = ImageDraw.Draw(img)
        ls = wrap(di, " ".join(x[2] for x in c), cf, 900)
        for k, l in enumerate(ls):
            tw = di.textlength(l, font=cf)
            di.text(((W - tw) / 2, cap_y + k * 80), l, font=cf, fill=(255, 255, 255, 255), stroke_width=5, stroke_fill=(15, 15, 12, 255))
        img.save(f"{d}/c{n:03d}.png"); lines += [f"file c{n:03d}.png", f"duration {e - s0:.3f}"]; t = e
    lines += ["file blank.png", "duration 6.000", "file blank.png"]
    open(f"{d}/caps.txt", "w").write("\n".join(lines) + "\n")
    ec = Image.new("RGB", (W, H), INK); de = ImageDraw.Draw(ec)
    de.text((90, 520), "ESTER ZEN", font=archivo(30, "SemiBold"), fill=OR)
    body, call = CTA[cta]; bf = archivo(66, "Bold"); y = 600
    for l in wrap(de, body, bf, 900): de.text((90, y), l, font=bf, fill=PAPER); y += 86
    y += 60; de.rectangle([90, y, 990, y + 130], outline=OR, width=4)
    cf2 = archivo(54, "Bold"); tw = de.textlength(call, font=cf2); de.text(((W - tw) / 2, y + 34), call, font=cf2, fill=OR)
    de.text((90, 1720), "@esterzen  ·  esterzen.com", font=archivo(32, "Regular"), fill=PAPER)
    ec.save(f"{d}/end.png")
    return " ".join(x[2] for x in words)
