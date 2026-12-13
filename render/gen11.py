import os, base64; from lib import *
OUT="/home/claude/render/w14"; os.makedirs(OUT,exist_ok=True); X={}
U="/mnt/user-data/uploads/"
def img(f): return "data:image/jpeg;base64,"+base64.b64encode(open(U+f,"rb").read()).decode()
def fotoman(f, lines, hl, label, pos="center", h=1350, ph=760):
    # foto no topo, manchete Anton embaixo; hl = linha em laranja
    ls=''.join(f'<div style="color:{OR if l==hl else INK}">{l}</div>' for l in lines)
    body=(f'<div style="position:absolute;left:0;right:0;top:0;height:{ph}px;background:url({img(f)}) {pos}/cover"></div>'
          f'<div class=lab style="position:absolute;top:60px;left:70px;color:#fff;text-shadow:0 2px 8px rgba(0,0,0,.5)">{label}</div>'
          f'<div style="position:absolute;left:70px;right:70px;top:{ph+50}px;font-family:Anton,sans-serif;font-size:78px;line-height:1.06;text-transform:uppercase">{ls}</div>'
          f'<div class=lab style="position:absolute;bottom:60px;left:70px;right:70px;display:flex;justify-content:space-between;font-size:20px;opacity:.75"><span>ESTER ZEN</span><span>@ESTERZEN</span></div>')
    return doc(1080,h,body)

# Estático ter 15 (foto + manchete) e Google
X["E10-dezembro"]=fotoman("c9922bdd-vir_3463.jpg",["Em dezembro, o cliente entra.","A equipe decide","se ele compra."],"A equipe decide","VENDAS",pos="center 40%")
X["G10-dezembro"]=X["E10-dezembro"]

# Carrossel qua 16 — temporário de fim de ano
L="ATENDIMENTO · LIDERANÇA"
X["C10-01"]=rev(1, AUTO+T("O temporário chegou hoje.",120,1.0)+T("<i>E já está no balcão.</i>",130,1.0)+END, label=L)
X["C10-02"]=rev(2, T("Dezembro: loja cheia, contratação às pressas.",92,1.05)+Q("“Fica do lado da fulana e vai pegando.”",72)+AUTO+T("<i>E a fulana está atendendo três clientes ao mesmo tempo.</i>",80,1.08), label=L)
X["C10-03"]=rev(3, T("Para o cliente,",110,1.0)+T("<i>não existe temporário.</i>",116,1.0)+AUTO+P("Ele não sabe quem entrou ontem. Ele lembra de como foi atendido e decide se volta em janeiro.",42), label=L)
X["C10-04"]=rev(4, '<div class=lab style="color:#AE3A2C">NA PRÁTICA</div>'+T("O primeiro dia",116,1.0)+T("<i>decide o mês.</i>",130,1.0)+AUTO+P("Duas horas de integração antes do balcão poupam semanas de correção no meio da correria.",42), label=L)
X["C10-05"]=rev(5, AUTO+T("Quem não foi ensinado improvisa.",110)+T("<i>E o improviso vira o padrão da loja.</i>",112,1.0)+END, dark=True, label=L)
X["C10-06"]=rev(6, T("O que ensinar <i>antes do balcão:</i>",104,1.0)+AUTO+OL(["Como a loja cumprimenta e como se despede.","Os cinco produtos que mais saem e o que dizer de cada um.","O que fazer quando não sabe a resposta, e a quem chamar."],42), label=L)
X["C10-07"]=rev(7, T("E também:",110,1.0)+AUTO+OL(["Troca, prazo e formas de pagamento, por escrito.","Como agir com fila: avisar quem espera que já vai ser atendido.","O que nunca se diz ao cliente nesta loja."],42), label=L)
X["C10-08"]=rev(8, AUTO+T("Escreva",120)+T("<i>uma vez.</i>",130,1.0)+P("Uma folha com o padrão de atendimento serve para este temporário, para o do ano que vem e para quem entrar em março.",42)+END, label=L)
X["C10-09"]=rev(9, T("Para esta semana:",110,1.0)+AUTO+OL(["Escolha alguém da equipe fixa como referência de cada temporário.","Reserve dez minutos no fim do dia para as dúvidas.","Pergunte ao temporário qual situação ele não soube resolver."],42), label=L)
X["C10-10"]=rev(10, T("Temporário bem integrado",104,1.0)+T("<i>atende como quem é da casa.</i>",110,1.0)+END, dark=True, label=L, cta=EQ)
X["G10-temporario"]=rev(0, '<div class=lab style="color:#AE3A2C">ATENDIMENTO</div>'+T("Para o cliente,",120,1.0)+T("<i>não existe temporário.</i>",124,1.0)+AUTO+P("O que ensinar antes de colocar o temporário no balcão: o padrão da loja, os produtos que mais saem e a quem chamar quando não sabe.",40), label="ATENDIMENTO", cta=EQ)

# Google IA sex 18
X["G10-ia-cortar"]=rev(0, '<div class=lab style="color:#AE3A2C">IA NA GESTÃO</div>'+T("Antes de automatizar,",116,1.0)+T("<i>corte.</i>",150,1.0)+AUTO+P("Liste os relatórios e planilhas da semana e pergunte quem usa cada um. O que ninguém usa não precisa de IA; precisa sair.",40), label="IA NA GESTÃO", cta=IA)

# Stories
V="VENDAS · ATENDIMENTO"
X["2026-12-15-1"]=s(1, T("Loja cheia,",120)+T("<i>cliente esperando em pé.</i>",116,1.0)+P("Ninguém olhou para ele ainda.",44)+NEXT,V)
X["2026-12-15-2"]=s(2, T("A espera irrita.",120)+T("<i>Ser ignorado faz ir embora.</i>",116,1.0)+NEXT,V,dark=True)
X["2026-12-15-3"]=s(3, T("Na correria de dezembro:",104,1.0)+OL(["Olhe para quem chegou, mesmo atendendo outra pessoa.","Diga: “Já te atendo.”","Quando chegar a vez, agradeça a espera."],42),V,EQ)

X["2026-12-16-1"]=s(1, T("“Fica do lado da fulana",110,1.0)+T("<i>e vai pegando.”</i>",120)+P("É assim que muito temporário começa em dezembro.",44)+NEXT,"ATENDIMENTO · LIDERANÇA")
X["2026-12-16-2"]=cad(["Para o cliente,","não existe","temporário."],"temporário.",2)
X["2026-12-16-3"]=s(3, T("O que ensinar",116)+T("<i>antes do balcão:</i>",116)+P("Está no carrossel de hoje, com um roteiro para a primeira semana.",42),"ATENDIMENTO · LIDERANÇA",EQ)

X["2026-12-17-1"]=s(1, T("Fim de ano,",120)+T("<i>equipe cansada.</i>",130)+P("E o líder tentando animar todo mundo.",44)+NEXT,"LIDERANÇA")
X["2026-12-17-2"]=s(2, T("Motivação oscila.",120)+T("<i>Combinado claro segura.</i>",120,1.0)+NEXT,"LIDERANÇA",dark=True)
X["2026-12-17-3"]=s(3, T("Para estes dias:",110)+OL(["Combine escala e pausas da semana e cumpra.","Diga a prioridade de cada dia logo na abertura.","No fechamento, diga o que deu certo."],42),"LIDERANÇA",LI)

X["2026-12-18-1"]=s(1, T("Quantos relatórios a sua equipe faz",100,1.0)+T("<i>que ninguém lê?</i>",130)+NEXT,"IA NA GESTÃO")
X["2026-12-18-2"]=s(2, T("Antes de automatizar,",116,1.0)+T("<i>corte.</i>",170)+P("IA em cima do que ninguém usa só faz o inútil mais rápido.",44)+NEXT,"IA NA GESTÃO",dark=True)
X["2026-12-18-3"]=s(3, T("Esta semana:",110)+OL(["Liste as planilhas e relatórios da rotina.","Ao lado de cada um, escreva quem usa e para quê.","O que ninguém usa, pare de fazer."],42),"IA NA GESTÃO",IA)

X["2026-12-19-1"]=s(1, T("Quem comprou presente",110,1.0)+T("<i>na sua loja esta semana…</i>",110,1.0)+NEXT,"VENDAS")
X["2026-12-19-2"]=cad(["Venda de Natal","é o começo","da relação."],"é o começo",2)
X["2026-12-19-3"]=s(3, T("No balcão:",110)+OL(["Peça o contato, com a permissão do cliente.","Anote o que ele comprou e para quem.","Em janeiro, mande uma mensagem pessoal, sem promoção."],42),"VENDAS",EQ)

X["2026-12-20-1"]=s(1, T("Antes do balanço dos números,",100,1.0)+T("<i>faça o das pessoas.</i>",116)+NEXT,"LIDERANÇA")
X["2026-12-20-2"]=s(2, T("Elogio genérico",120)+T("<i>não ensina ninguém a repetir.</i>",110,1.0)+NEXT,"LIDERANÇA",dark=True)
X["2026-12-20-3"]=s(3, T("Esta semana:",110)+P("Diga a cada pessoa da equipe uma coisa que ela fez bem no ano, com o exemplo. Uma frase por pessoa.",46),"LIDERANÇA",LI)

for k,v in X.items(): open(f"{OUT}/{k}.html","w").write(v)
print(len(X))
