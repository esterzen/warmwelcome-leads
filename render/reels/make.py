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

V = {
    "v50": dict(label="ESTER ZEN · ATENDIMENTO", hook=["Atendimento é como banho:", "se parar, fica feio."], cta="EQ",
                fix={}),
    "v59": dict(label="ESTER ZEN · LIDERANÇA", hook=["“Minha equipe não engaja.”", "Campanha não resolve isso."], cta="LI",
                fix={}),
    "v44": dict(label="ESTER ZEN · VENDAS", hook=["Abriu a loja", "e ficou esperando o cliente?"], cta="EQ",
                fix={0: "Veja,", "partinha,": "portinha,"}),
}
CTA = {
    "EQ": ("Treinamento de atendimento e vendas dentro da sua empresa, fechado para a sua equipe.", "Mande EQUIPE no direct"),
    "LI": ("Workshop in-company para líderes: do líder gargalo ao líder que desenvolve a equipe.", "Mande LÍDER no direct"),
}

words_all = json.load(open("/home/claude/reels/words.json"))
OUT = "/home/claude/reels/out"
os.makedirs(OUT, exist_ok=True)

for v, cfg in V.items():
    d = os.path.join(OUT, v)
    os.makedirs(d, exist_ok=True)
    words = [list(w) for w in words_all[v]]
    for k, val in cfg["fix"].items():
        if isinstance(k, int):
            words[k][2] = val
        else:
            for w in words:
                if w[2] == k:
                    w[2] = val
    # title overlay
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    box = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(box).rounded_rectangle([40, 150, 1040, 420], radius=22, fill=(20, 20, 17, 220))
    im.alpha_composite(box)
    dr = ImageDraw.Draw(im)
    dr.text((80, 180), cfg["label"], font=archivo(28, "SemiBold"), fill=OR + (255,))
    f = archivo(64, "Bold")
    dr.text((80, 225), cfg["hook"][0], font=f, fill=(255, 255, 255, 255))
    dr.text((80, 305), cfg["hook"][1], font=f, fill=OR + (255,))
    im.save(f"{d}/title.png")
    # captions
    chunks, cur = [], []
    for i, w in enumerate(words):
        cur.append(w)
        txt = " ".join(x[2] for x in cur)
        nxt = words[i + 1] if i + 1 < len(words) else None
        gap = (nxt[0] - w[1]) if nxt else 9
        if len(txt) >= 26 or gap > 0.5 or re.search(r"[.?!,:]$", w[2]) and len(txt) > 12 or not nxt:
            chunks.append(cur)
            cur = []
    cf = archivo(60, "Bold")
    blank = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    blank.save(f"{d}/blank.png")
    lines = ["ffconcat version 1.0"]
    t = 0.0
    for n, c in enumerate(chunks):
        s, e = c[0][0], c[-1][1]
        nxt_s = chunks[n + 1][0][0] if n + 1 < len(chunks) else e + 0.4
        e = min(max(e + 0.15, s + 0.6), nxt_s)
        if s > t + 0.01:
            lines += [f"file blank.png", f"duration {s - t:.3f}"]
        img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        di = ImageDraw.Draw(img)
        txt = " ".join(x[2] for x in c)
        ls = wrap(di, txt, cf, 880)
        y0 = 1480 - (len(ls) - 1) * 40
        for k, l in enumerate(ls):
            tw = di.textlength(l, font=cf)
            di.text(((W - tw) / 2, y0 + k * 80), l, font=cf, fill=(255, 255, 255, 255), stroke_width=5, stroke_fill=(15, 15, 12, 255))
        img.save(f"{d}/c{n:03d}.png")
        lines += [f"file c{n:03d}.png", f"duration {e - s:.3f}"]
        t = e
    lines += ["file blank.png", "duration 6.000", "file blank.png"]
    open(f"{d}/caps.txt", "w").write("\n".join(lines) + "\n")
    # end card
    ec = Image.new("RGB", (W, H), INK)
    de = ImageDraw.Draw(ec)
    de.text((90, 520), "ESTER ZEN", font=archivo(30, "SemiBold"), fill=OR)
    body, call = CTA[cfg["cta"]]
    bf = archivo(66, "Bold")
    y = 600
    for l in wrap(de, body, bf, 900):
        de.text((90, y), l, font=bf, fill=PAPER)
        y += 86
    y += 60
    de.rectangle([90, y, 990, y + 130], outline=OR, width=4)
    cf2 = archivo(54, "Bold")
    tw = de.textlength(call, font=cf2)
    de.text(((W - tw) / 2, y + 34), call, font=cf2, fill=OR)
    de.text((90, 1720), "@esterzen  ·  esterzen.com", font=archivo(32, "Regular"), fill=PAPER)
    ec.save(f"{d}/end.png")
    json.dump({"dur": words[-1][1], "chunks": len(chunks), "text": " ".join(x[2] for x in words)}, open(f"{d}/info.json", "w"), ensure_ascii=False)
    print(v, len(chunks), words[-1][1])
