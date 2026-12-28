import os, base64; from lib import *
OUT="/home/claude/render/w16"; os.makedirs(OUT,exist_ok=True); X={}
U="/mnt/user-data/uploads/"
def img(f): return "data:image/jpeg;base64,"+base64.b64encode(open(U+f,"rb").read()).decode()
def fotoman(f, lines, hl, label, pos="center", h=1350, ph=760):
    # foto no topo, manchete Anton embaixo; hl = linha em laranja
    ls=''.join(f'<div style="color:{OR if l in (hl if isinstance(hl,list) else [hl]) else INK}">{l}</div>' for l in lines)
    body=(f'<div style="position:absolute;left:0;right:0;top:0;height:{ph}px;background:url({img(f)}) {pos}/cover"></div>'
          f'<div class=lab style="position:absolute;top:60px;left:70px;color:#fff;text-shadow:0 2px 8px rgba(0,0,0,.5)">{label}</div>'
          f'<div style="position:absolute;left:70px;right:70px;top:{ph+50}px;font-family:Anton,sans-serif;font-size:78px;line-height:1.06;text-transform:uppercase">{ls}</div>'
          f'<div class=lab style="position:absolute;bottom:60px;left:70px;right:70px;display:flex;justify-content:space-between;font-size:20px;opacity:.75"><span>ESTER ZEN</span><span>@ESTERZEN</span></div>')
    return doc(1080,h,body)


X["G12-atendimento"]=rev(0, '<div class=lab style="color:#AE3A2C">ATENDIMENTO</div>'+T("Atendimento é como banho:",104,1.0)+T("<i>se parar, fica feio.</i>",120,1.0)+AUTO+P("É o atendimento que faz o cliente voltar, indicar e falar bem de você. Olhe para ele como processo, com ferramenta para quem atende.",40), label="ATENDIMENTO", cta=EQ)
X["G12-ativo"]=rev(0, '<div class=lab style="color:#AE3A2C">VENDAS</div>'+T("Esperar não é",120,1.0)+T("<i>comportamento comercial.</i>",110,1.0)+AUTO+P("Em janeiro, vá até o cliente: retome o contato com quem comprou no fim do ano, com uma mensagem pessoal e sem promoção.",40), label="VENDAS", cta=EQ)
V="VENDAS · ATENDIMENTO"
X["2026-12-29-1"]=s(1, T("Atendimento não é",116,1.0)+T("<i>só um atendimento.</i>",120,1.0)+NEXT,V)
X["2026-12-29-2"]=cad(["Parou de cuidar,","o cliente","percebe."],"percebe.",2)
X["2026-12-29-3"]=s(3, T("Para janeiro:",110)+OL(["Escolha um momento do atendimento para olhar de perto.","Escreva como ele deve acontecer.","Treine a equipe nesse passo."],42),V,EQ)
X["2026-12-30-1"]=s(1, T("Antes de fechar o ano,",110,1.0)+T("<i>feche os combinados.</i>",120,1.0)+NEXT,"LIDERANÇA")
X["2026-12-30-2"]=s(2, T("O que ficou prometido",110,1.0)+T("<i>e não foi feito?</i>",126,1.0)+NEXT,"LIDERANÇA",dark=True)
X["2026-12-30-3"]=s(3, T("Esta semana:",110)+OL(["Liste o que você prometeu à equipe.","Diga o que vai cumprir e quando.","Diga o que não vai, e por quê."],42),"LIDERANÇA",LI)
X["2026-12-31-1"]=s(1, T("“Minha equipe",126,1.0)+T("<i>não engaja.”</i>",136)+NEXT,"LIDERANÇA")
X["2026-12-31-2"]=cad(["Engajamento","começa pelo","respeito."],"respeito.",2)
X["2026-12-31-3"]=s(3, T("Para 2027:",120)+P("Antes de campanha, bônus ou meta nova, pergunte: a minha equipe se sente respeitada aqui?",46),"LIDERANÇA",LI)
X["2027-01-01-1"]=s(1, T("Feliz 2027.",140)+P("Uma tarefa para a primeira semana.",46)+NEXT,"IA NA GESTÃO")
X["2027-01-01-2"]=s(2, T("Qual rotina da sua equipe",108,1.0)+T("<i>depende de alguém lembrar?</i>",112,1.0)+NEXT,"IA NA GESTÃO",dark=True)
X["2027-01-01-3"]=s(3, T("Escreva essa rotina.",110,1.0)+P("Separe o que é decisão do que é execução. A decisão fica com você. O texto completo está no meu LinkedIn.",44),"IA NA GESTÃO",IA)
X["2027-01-02-1"]=s(1, T("Janeiro chegou.",120)+T("<i>O cliente não vai bater na porta.</i>",108,1.0)+NEXT,V)
X["2027-01-02-2"]=s(2, T("Esperar não é",126)+T("<i>comportamento comercial.</i>",112,1.0)+NEXT,V,dark=True)
X["2027-01-02-3"]=s(3, T("Primeira semana do ano:",100,1.0)+OL(["Liste dez clientes que compraram no Natal.","Mande uma mensagem pessoal para cada um.","Anote quem respondeu."],42),V,EQ)
X["2027-01-03-1"]=s(1, T("Amanhã a equipe volta.",110,1.0)+T("<i>Qual é a prioridade?</i>",120,1.0)+NEXT,"LIDERANÇA")
X["2027-01-03-2"]=cad(["Equipe sem","prioridade","faz tudo pela metade."],"prioridade",2)
X["2027-01-03-3"]=s(3, T("Na reunião de segunda:",104,1.0)+OL(["Diga a prioridade da semana em uma frase.","Diga o porquê.","Pergunte o que pode atrapalhar."],42),"LIDERANÇA",LI)
for k,v in X.items(): open(f"{OUT}/{k}.html","w").write(v)
print(len(X))
