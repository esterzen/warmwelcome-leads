PAPER="#EDE8E1"; INK="#1B1B17"; RED="#AE3A2C"; OR="#E2471F"
FONTS='<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Archivo:wght@400;500;700&family=Anton&family=Caveat:wght@500;700&display=block" rel="stylesheet">'
def doc(w,h,body,bg=PAPER):
    return f'''<!doctype html><html><head><meta charset="utf-8">{FONTS}<style>
*{{margin:0;padding:0;box-sizing:border-box}} html,body{{width:{w}px;height:{h}px;overflow:hidden;background:{bg}}}
.ser{{font-family:'Instrument Serif',serif;letter-spacing:-.01em}} .ser i{{color:{RED}}}
.dark .ser i{{color:{OR}}}
.sans{{font-family:Archivo,sans-serif}}
.lab{{font-family:Archivo,sans-serif;font-size:22px;letter-spacing:.18em;text-transform:uppercase}}
.wrap{{position:absolute;inset:0;padding:70px 80px;display:flex;flex-direction:column}}
.top{{display:flex;justify-content:space-between;border-bottom:2px solid currentColor;padding-bottom:22px}}
.mid{{flex:1;display:flex;flex-direction:column;gap:30px;padding-top:50px}}
.foot{{display:flex;justify-content:space-between;opacity:.75;font-size:20px}}
ol{{list-style:none;counter-reset:n}} ol li{{counter-increment:n;display:flex;gap:28px;border-top:1.5px solid currentColor;padding:22px 0;font-family:Archivo,sans-serif;line-height:1.35}}
ol li:before{{content:counter(n);font-family:'Instrument Serif',serif;font-style:italic;color:{RED};font-size:1.4em;line-height:1}}
.dark ol li:before{{color:{OR}}}
.box{{border:2px solid currentColor;padding:30px 36px;font-family:Archivo,sans-serif;font-size:32px;line-height:1.4}}
</style></head><body>{body}</body></html>'''
AUTO='<div style="flex:1"></div>'; END='<div style="flex:1"></div>'
def T(t,sz=110,lh=1.05): return f'<div class=ser style="font-size:{sz}px;line-height:{lh}">{t}</div>'
def P(t,sz=40,op=1): return f'<div class=sans style="font-size:{sz}px;line-height:1.4;opacity:{op}">{t}</div>'
def OL(items,sz=44): return '<ol style="font-size:%dpx">'%sz+''.join(f'<li><span>{i}</span></li>' for i in items)+'</ol>'
def Q(t,sz=66): return f'<div class=ser style="font-size:{sz}px;line-height:1.15;border-left:6px solid {RED};padding-left:34px"><i>{t}</i></div>'
def rev(n,inner,label,h=1350,dark=False,total=10,cta=None):
    bg=INK if dark else PAPER; fg=PAPER if dark else INK
    num=f"{n:02d} / {total:02d}" if n else "@ESTERZEN"
    if h>1500: num=f"{n:02d} / {total}" if n else "@ESTERZEN"
    box=f'<div class=box style="margin-top:40px">{cta}</div>' if cta else ''
    body=f'<div class="wrap{" dark" if dark else ""}" style="color:{fg}"><div class="top lab"><span>{label}</span><span>{num}</span></div><div class=mid>{inner}</div>{box}<div class="foot lab" style="padding-top:40px"><span>ESTER ZEN</span><span>ESTERZEN.COM</span></div></div>'
    return doc(1080,h,body,bg)
def cad(lines,mark,n,tot=3):
    ls=''.join(f'<div style="height:160px;display:flex;align-items:center">'+(f'<span style="background:linear-gradient(transparent 45%,#F2D24B 45%,#F2D24B 92%,transparent 92%);padding:0 6px">{l}</span>' if l==mark else l)+'</div>' for l in lines)
    body=f'''<div style="position:absolute;inset:0;background:linear-gradient(#CFBFA2,#BFAA8B)"></div>
<div style="position:absolute;left:60px;top:300px;width:920px;height:1260px;background:#FAF7EE;transform:rotate(-2deg);box-shadow:0 20px 50px rgba(0,0,0,.25);
background-image:repeating-linear-gradient(transparent 0 78px,#B9CCE0 78px 80px);background-position:0 40px">
<div style="position:absolute;left:110px;top:0;bottom:0;width:3px;background:#E59A9A"></div>
<div style="position:absolute;left:360px;top:-30px;width:210px;height:70px;background:rgba(240,232,200,.85)"></div>
<div style="position:absolute;left:170px;right:40px;top:200px;font-family:Caveat,cursive;font-weight:500;font-size:92px;color:#1F2E5A">{ls}</div>
<div style="position:absolute;left:180px;bottom:150px;font-family:Archivo;font-size:22px;letter-spacing:.2em;color:#6B5A44">{n:02d} / {tot:02d} · @ESTERZEN</div>
<div style="position:absolute;right:70px;bottom:130px;font-family:Caveat;font-size:90px;font-weight:700;color:#1F2E5A">— Ester</div></div>'''
    return doc(1080,1920,body,'#C8B697')
EQ="Treinamento de atendimento e vendas <b>dentro da sua empresa</b>, fechado para a sua equipe. Mande <b>EQUIPE</b> no direct."
LI="Workshop in-company para líderes: <b>do líder gargalo ao líder que desenvolve</b>. Mande <b>LÍDER</b> no direct."
IA="Imersão in-company <b>IA que resolve</b>: seus gestores saem com a ferramenta rodando, sem programador. Mande <b>IA</b> no direct."
NEXT='<div class=lab style="opacity:.7;margin-top:20px">CONTINUA →</div>'
def s(n,inner,label,cta=None,dark=False): return rev(n,AUTO+inner+END,label,h=1920,dark=dark,total=3,cta=cta)
