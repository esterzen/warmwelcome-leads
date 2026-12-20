import os, base64; from lib import *
OUT="/home/claude/render/w15"; os.makedirs(OUT,exist_ok=True); X={}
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


X["E11-atendido"]=fotoman("a5995c4a-vir_3423.jpg",["O cliente esquece o preço.","Lembra de como","foi atendido."],["Lembra de como","foi atendido."],"VENDAS",pos="center 45%")
X["G11-atendido"]=X["E11-atendido"]
L="VENDAS · ATENDIMENTO"
X["C11-01"]=rev(1, AUTO+T("Depois do Natal, ele volta.",116,1.0)+T("<i>Com uma sacola e um cupom de troca.</i>",104,1.05)+END, label=L)
X["C11-02"]=rev(2, T("Dia 26, fila da troca.",100,1.05)+Q("“É só uma troca, né?”",76)+AUTO+T("<i>E o atendimento vira burocracia.</i>",84,1.08), label=L)
X["C11-03"]=rev(3, T("Quem vem trocar",110,1.0)+T("<i>já é seu cliente.</i>",120,1.0)+AUTO+P("Ganhou um presente da sua loja e ainda não escolheu nada nela. É a primeira vez que ele decide alguma coisa aí dentro.",42), label=L)
X["C11-04"]=rev(4, '<div class=lab style="color:#AE3A2C">NA PRÁTICA</div>'+T("A troca é",116,1.0)+T("<i>uma segunda venda.</i>",126,1.0)+AUTO+P("Quem atende a troca com a mesma atenção da venda ganha um cliente que antes era só presenteado.",42), label=L)
X["C11-05"]=rev(5, AUTO+T("Troca mal atendida",110)+T("<i>vira o último contato com a loja.</i>",110,1.0)+END, dark=True, label=L)
X["C11-06"]=rev(6, T("Na hora <i>da troca:</i>",110,1.0)+AUTO+OL(["Receba como cliente novo: “O que você gostaria de levar?”","Pergunte para que ele quer a peça, não só o tamanho.","Mostre uma opção a mais, sem empurrar."],42), label=L)
X["C11-07"]=rev(7, T("E também:",110,1.0)+AUTO+OL(["Política de troca escrita e conhecida por toda a equipe.","Nos dias de pico, alguém só para as trocas.","Peça o contato, com permissão, para avisar novidades."],42), label=L)
X["C11-08"]=rev(8, AUTO+T("Combine antes",120)+T("<i>com a equipe.</i>",126,1.0)+P("É a semana em que mais gente entra na loja sem ter escolhido nada. Dez minutos de conversa antes de abrir mudam a semana.",42)+END, label=L)
X["C11-09"]=rev(9, T("Para esta semana:",110,1.0)+AUTO+OL(["Leiam juntos a política de troca.","Treinem a primeira frase: “O que você gostaria de levar?”","No fim do dia, contem quantas trocas viraram uma compra a mais."],42), label=L)
X["C11-10"]=rev(10, T("Quem trocou bem",110,1.0)+T("<i>volta para comprar.</i>",116,1.0)+END, dark=True, label=L, cta=EQ)
X["G11-troca"]=rev(0, '<div class=lab style="color:#AE3A2C">ATENDIMENTO</div>'+T("A troca é",120,1.0)+T("<i>uma segunda venda.</i>",126,1.0)+AUTO+P("Quem vem trocar já é seu cliente e ainda não escolheu nada na sua loja. Receba como cliente novo: “O que você gostaria de levar?”",40), label="ATENDIMENTO", cta=EQ)
X["G11-ia"]=rev(0, '<div class=lab style="color:#AE3A2C">IA NA GESTÃO</div>'+T("A regra que só você sabe",110,1.0)+T("<i>trava a equipe.</i>",120,1.0)+AUTO+P("Escolha um processo que só existe na sua cabeça e escreva as regras dele. É o primeiro passo para colocar IA na gestão, sem programador.",40), label="IA NA GESTÃO", cta=IA)
V="VENDAS · ATENDIMENTO"
X["2026-12-21-1"]=s(1, T("Última semana antes do Natal.",104,1.0)+T("<i>O cliente vem com pressa.</i>",116,1.0)+NEXT,V)
X["2026-12-21-2"]=s(2, T("Pacote bonito,",120)+T("<i>despedida apressada.</i>",120,1.0)+P("E o fim da compra é o que ele leva para casa.",44)+NEXT,V,dark=True)
X["2026-12-21-3"]=s(3, T("No fechamento:",110)+OL(["Entregue a sacola olhando para o cliente.","Diga o que fazer se precisar trocar.","Agradeça pelo nome, se souber."],42),V,EQ)
X["2026-12-22-1"]=s(1, T("Ele já pagou,",120)+T("<i>mas ainda não foi embora.</i>",116,1.0)+NEXT,"VENDAS")
X["2026-12-22-2"]=cad(["O cliente esquece","o preço.","Lembra de como","foi atendido."],"foi atendido.",2)
X["2026-12-22-3"]=s(3, T("Esta semana:",110)+P("Peça a cada pessoa da equipe que observe um atendimento de um colega e conte o que o cliente sentiu, não o que ele comprou.",46),"VENDAS",EQ)
X["2026-12-23-1"]=s(1, T("Dia 26",130)+T("<i>começa a fila da troca.</i>",116,1.0)+NEXT,V)
X["2026-12-23-2"]=s(2, T("A troca é",130)+T("<i>uma segunda venda.</i>",126,1.0)+NEXT,V,dark=True)
X["2026-12-23-3"]=s(3, T("O que fazer na troca:",104,1.0)+P("Está no carrossel de hoje, com o roteiro para combinar com a equipe antes de abrir a loja.",44),V,EQ)
X["2026-12-24-1"]=s(1, T("Véspera de Natal.",120)+T("<i>Equipe no limite.</i>",126)+NEXT,"LIDERANÇA")
X["2026-12-24-2"]=cad(["Quem serve","também precisa","ser servido."],"ser servido.",2)
X["2026-12-24-3"]=s(3, T("No fechamento de hoje:",104,1.0)+OL(["Agradeça a cada pessoa pelo nome.","Diga uma coisa concreta que ela fez no ano.","Cumpra o horário de saída combinado."],42),"LIDERANÇA",LI)
X["2026-12-25-1"]=s(1, T("Feliz Natal.",140)+P("Hoje, uma pergunta para levar para 2027.",46)+NEXT,"IA NA GESTÃO")
X["2026-12-25-2"]=s(2, T("Qual regra da sua empresa",108,1.0)+T("<i>só existe na sua cabeça?</i>",116,1.0)+NEXT,"IA NA GESTÃO",dark=True)
X["2026-12-25-3"]=s(3, T("Em janeiro:",110)+P("Escreva essa regra numa folha, do jeito que explicaria para alguém novo. É o primeiro passo para tirar ela da sua cabeça. O texto completo está no meu LinkedIn.",44),"IA NA GESTÃO",IA)
X["2026-12-26-1"]=s(1, T("Hoje a loja",120)+T("<i>enche de troca.</i>",126)+NEXT,V)
X["2026-12-26-2"]=s(2, T("Quem vem trocar",120)+T("<i>já é seu cliente.</i>",126)+NEXT,V,dark=True)
X["2026-12-26-3"]=s(3, T("A primeira frase da troca:",100,1.0)+T("<i>“O que você gostaria de levar?”</i>",96,1.05)+P("E não: “Qual o problema com a peça?”",44),V,EQ)
X["2026-12-27-1"]=s(1, T("Planejamento de 2027",116,1.0)+T("<i>começa por onde?</i>",126)+NEXT,"IA NA GESTÃO")
X["2026-12-27-2"]=s(2, T("Antes da meta nova,",116,1.0)+T("<i>a regra escrita.</i>",130)+NEXT,"IA NA GESTÃO",dark=True)
X["2026-12-27-3"]=s(3, T("Esta semana:",110)+OL(["Liste três decisões que só você sabe tomar.","Escolha uma e escreva como decide.","Peça a alguém da equipe para seguir o que você escreveu."],42),"IA NA GESTÃO",IA)
for k,v in X.items(): open(f"{OUT}/{k}.html","w").write(v)
print(len(X))
