# Ajustes da conferência humana: Vestibular FATEC 1º semestre de 2027 (exame de 13/12/2026)
# Texto conferido com a imagem de cada página. Tema implícito: livros e literatura.
# 60 questões; a prova tem 5 h no total, incluindo a redação (que fica fora do simulado).
# Matéria: a do gabarito oficial; nas "Multidisciplinar", a matéria principal + tag "multidisciplinar".
# Poemas com direitos (Gullar, Szymborska, Langston Hughes) como imagem; o alt descreve sem transcrever.
# Castro Alves (século XIX, domínio público) vai transcrito.
# Gabarito: retificado oficial (Q10 e Q15 retificadas para B), sem anuladas, conferido com resolução própria.
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "tools"))
from aj import A, carregar, enun, tabela, completar

ID = "fatec-2027-1sem"
META = {
    "id": ID,
    "banca": "FATEC",
    "ano": 2027,
    "semestre": 1,
    "titulo": "Vestibular FATEC, 1º semestre de 2027",
    "fonte": "Centro Paula Souza",
    "dataExame": "2026-12-13",
    "duracaoMinutos": 300,
    "tema": "Literatura",
}

R = carregar(ID)
MULTI = ["multidisciplinar"]


def p(*paragrafos, classe=None):
    abre = f'<p class="{classe}">' if classe else "<p>"
    return "".join(abre + x + "</p>" for x in paragrafos)


def apoio(*paragrafos):
    return '<p class="apoio">' + A.join(paragrafos) + "</p>"


def fonte(t):
    return f'<p class="fonte">{t}</p>'


def url(u, data, extra="Adaptado."):
    return fonte(f"&lt;{u}&gt; Acesso em: {data}." + (" " + extra if extra else ""))


def chamada(t):
    return f'<p class="chamada">{t}</p>'


def figs(*pares):
    return [{"arquivo": a, "alt": t} for a, t in pares]


def ul(*itens):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in itens) + "</ul>"


def verso(*linhas):
    return '<p class="apoio">' + "<br>".join(linhas) + "</p>"


def alts(*textos):
    return dict(zip("ABCDE", textos))


def frac(a, b):
    return f"\\(\\dfrac{{{a}}}{{{b}}}\\)"


# ---------- textos compartilhados ----------
PERCY = (chamada("Leia o texto para responder às questões 07 e 08.")
         + p("Percy Jackson é o protagonista de alguns livros do autor Rick Riordan nos quais personagens, lugares e elementos da mitologia grega são transportados para o mundo contemporâneo. Um exemplo disso é <em>Mar de Monstros</em>, associado com a sequência 30–31–75–12, que corresponderia a coordenadas da região do Triângulo das Bermudas – uma área no Oceano Atlântico delimitada entre a Flórida (Estados Unidos), o arquipélago das Bermudas e Porto Rico."))

VERNE = (chamada("Leia o texto para responder às questões de 09 a 11.")
         + p("O cronograma de viagem, publicado no livro <em>A volta ao mundo em 80 dias</em>, de Júlio Verne, é esquematizado no quadro:")
         + tabela(["Trecho da viagem", "Meio de transporte usado", "Tempo previsto"],
                  [["De Londres ao Canal de Suez", "Navio e trem", "7 dias"],
                   ["Do Canal de Suez a Bombaim", "Navio", "13 dias"],
                   ["De Bombaim a Calcutá", "Trem", "3 dias"],
                   ["De Calcutá a Hong Kong", "Navio", "13 dias"],
                   ["De Hong Kong a Yokohama", "Navio", "6 dias"],
                   ["De Yokohama a São Francisco", "Navio", "22 dias"],
                   ["De São Francisco a Nova York", "Trem", "7 dias"],
                   ["De Nova York a Londres", "Navio e trem", "9 dias"]]))
P9 = p("Qual dos percursos apresentados nas alternativas corresponde a um quarto do tempo total previsto para a viagem?")

HEART = (chamada("Leia o diálogo entre Nick (de cabelo claro) e Charlie (de cabelo escuro) para responder às questões 13 e 14.")
         + "[[fig:1]]"
         + fonte("OSEMAN, A. <em>Heartstopper, volume 1</em>: dois garotos, um encontro. São Paulo: Seguinte, 2021. pp. 61 e 64."))
HEART_IMG = figs(("q13", "Quadrinho em preto e branco, num campo de rúgbi. Nick, de cabelo claro e segurando a bola, fala três balões: “… então já treinamos passe e pontos…”, “Ainda temos uns 15 minutos, então…” e “quer tentar o tackle?”. Charlie, de cabelo escuro e uniforme da escola, responde: “… Tackle?”. Nos quadros seguintes, os jogadores correm pelo gramado e Nick derruba Charlie num tackle."))
P13 = p("Suponha que, no momento do diálogo apresentado, um relógio analógico marque 10h45. Ao final do tempo que resta de treino, o menor ângulo formado entre os dois ponteiros está mais próximo de")

TABELA_P = (chamada("Considere o texto e a imagem da Tabela Periódica para responder às questões 24 e 25.")
            + p("No livro <em>O sonho de Mendeleiev: a verdadeira história da Química</em>, o narrador menciona as observações feitas por Dobereiner sobre as propriedades dos elementos químicos. Em 1829, o professor Dobereiner notou que o recém-descoberto elemento bromo tinha propriedades semelhantes às do cloro e às do iodo. Dobereiner começou a estudar a lista dos elementos conhecidos e acabou descobrindo outros dois grupos de elementos com o mesmo padrão: o estrôncio tinha propriedades semelhantes às do cálcio e do bário; e o selênio também tinha propriedades similares às do enxofre e do telúrio.")
            + "[[fig:1]]")
TABELA_IMG = figs(("q24", "Tabela periódica só com os símbolos dos elementos, sem números. Na coluna 2: Be, Mg, Ca, Sr, Ba, Ra (de cima para baixo). Na coluna 16: O, S, Se, Te, Po, Lv. Na coluna 17: F, Cl, Br, I, At, Ts. Cloro e enxofre estão no 3º período, bromo e cálcio no 4º, e bário no 6º."))
P24 = p("As propriedades químicas semelhantes mencionadas no texto podem ser explicadas pelo fato de os átomos desses elementos apresentarem")

POE = (chamada("Leia o texto para responder às questões 26 e 27.")
       + apoio("The falling of other Wills had compressed the victim of my cruelty into the substance of the freshly-spread plaster; the lime of which, with the flames, and the ammonia from the carcass, had then accomplished the portraiture as I saw it.")
       + fonte("POE, Edgar Allan. <em>The Black Cat.</em> 1843. &lt;https://tinyurl.com/44psjehu&gt; Acesso em: 26.09.2026."))
P26 = p("No texto, o narrador atribui o aparecimento da imagem na parede à ação das chamas e de materiais como a cal, presente no reboco da parede. Revestimentos à base de cal sofrem endurecimento devido à reação do hidróxido de cálcio com o dióxido de carbono do ar, conforme a equação:",
        "\\[\\text{Ca(OH)}_2\\text{(s)} + \\text{CO}_2\\text{(g)} \\rightarrow \\text{CaCO}_3\\text{(s)} + \\text{H}_2\\text{O}(\\ell)\\]",
        "Suponha que, durante o endurecimento de um revestimento semelhante ao descrito no texto, 7,4 kg de Ca(OH)<sub>2</sub>(s) reajam completamente com dióxido de carbono atmosférico.",
        "A massa de CO<sub>2</sub>(g) consumida nesse processo é, em quilogramas, de (Dados massas molares, em g/mol: Ca(OH)<sub>2</sub> = 74; CO<sub>2</sub> = 44)")

ORWELL = (chamada("Leia o texto para responder às questões 32 e 33.")
          + apoio("“My sight is failing”, she [Clover] said finally. Even when I was young I could not have read what was written there. But it appears to me that that wall looks different. Are the Seven Commandments the same as they used to be, Benjamin?”",
                  "For once Benjamin consented to break his rule, and he read out to her what was written on the wall. There was nothing there now except a single Commandment. It ran:",
                  "ALL ANIMALS ARE EQUAL.<br>BUT SOME ANIMALS ARE MORE EQUAL THAN OTHERS.")
          + fonte("ORWELL, George. <em>Animal Farm.</em> Harlow: Pearson Education Limited, 1996. pp. 80-81."))
P32 = p("Na sentença “Are the Seven Commandments the same as they used to be, Benjamin?”, a locução verbal “used to” traz a ideia de que algo")

ASIMOV = (chamada("Leia o texto para responder às questões de 46 a 48.")
          + apoio("Publicado em 1950, o livro <em>Eu, Robô</em>, escrito por Isaac Asimov, enumera as Três Leis da Robótica:",
                  "<strong>1ª Lei:</strong> um robô não pode ferir um humano ou permitir que um humano sofra algum mal;",
                  "<strong>2ª Lei:</strong> os robôs devem obedecer às ordens dos humanos, exceto nos casos em que tais ordens entrem em conflito com a Primeira lei; e",
                  "<strong>3ª Lei:</strong> um robô deve proteger sua própria existência, desde que não entre em conflito com as leis anteriores.",
                  "Com o livro, a ficção científica deixou de ser fantasia para entrar no campo da discussão ética sobre a nossa relação com a tecnologia.")
          + url("https://tinyurl.com/uj53au", "29.08.2026"))
P46 = p("Um argumento dedutivo é válido quando sua conclusão decorre necessariamente das premissas.",
        "Considerando as Leis da Robótica apresentadas no texto, assinale a alternativa que apresenta um argumento dedutivo válido.")

PREMIO = (chamada("Leia o texto para responder às questões 50 e 51.")
          + p("O Prêmio Literário José Saramago (PLJS) foi criado em celebração à conquista do Prêmio Nobel de Literatura por José Saramago, em 1998. O PLJS é concedido bienalmente desde 1999 e foi atribuído a uma mulher pela primeira vez em 2003, fato que só voltou a ocorrer em 2011."))
P50 = p("Suponha que, a partir de 2011, o intervalo entre duas premiações femininas consecutivas seja sempre quatro vezes o intervalo entre as duas citadas. Mantido esse padrão, o ano em que ocorreria a próxima premiação de uma mulher seria")

CASTRO = (chamada("Leia o texto para responder às questões de 52 a 54.")
          + verso("Filhos do século das luzes!", "Filhos da Grande nação!", "Quanto ante Deus vos mostrardes,", "Tereis um livro na mão:",
                  "O livro – esse audaz guerreiro", "Que conquista o mundo inteiro", "Sem nunca ter Waterloo¹...",
                  "<strong>Eólo² de pensamentos,</strong>", "<strong>Que abrira a gruta dos ventos</strong>", "<strong>Donde a Igualdade voou!...</strong>", "[...]")
          + verso("Oh! Bendito o que semeia", "Livros... livros à mão cheia...", "E manda o povo pensar!", "O livro caindo n’alma",
                  "É germe – que faz a palma,", "É chuva – que faz o mar.")
          + fonte("ALVES, Castro. O Livro e A América. In <em>Espumas Flutuantes</em>. São Paulo: Ediouro, s.d. pp. 4-5.")
          + fonte("1. <strong>Waterloo</strong>: referência à batalha de Waterloo, confronto decisivo travado em 1815 que levou à derrota de Napoleão. 2. <strong>Eólo</strong>: guardião dos ventos na mitologia grega."))
P52 = p("A passagem em que o eu lírico se dirige diretamente aos interlocutores ocorre em")

CAROLINA = (chamada("Leia o texto para responder às questões de 55 a 57.")
            + apoio("…Passei o resto da tarde escrevendo. As quatro e meia o senhor Heitor ligou a luz. Dei banho nas crianças e preparei <strong>para</strong> sair. Fui catar papel, <strong>mas</strong> estava indisposta. Vim embora <strong>porque</strong> o frio era demais. <strong>Quando</strong> cheguei em casa era 22,30. Liguei o radio. Tomei banho. Esquentei comida. Li um pouco. Não sei dormir sem ler. Gosto de manusear um livro. O livro é a melhor invenção do homem.")
            + fonte("JESUS, Carolina Maria de. <em>Quarto de despejo: diário de uma favelada</em>. São Paulo: Ática, 2014. p. 21."))
P55 = p("Os termos em destaque expressam, respectivamente, o sentido de")

MEME = (chamada("Leia o texto para responder às questões 59 e 60.")
        + "[[fig:1]]" + url("https://tinyurl.com/42dkuk6y", "24.09.2026", "Original colorido."))
MEME_IMG = figs(("q59", "Meme feito sobre a capa do livro Dom Casmurro, de Machado de Assis. No meio da capa aparece uma postagem de rede social de “Maíra do bairro”, que diz: “Ta tudo normal mas de repente minha cabeça cria varias paranoias sobre coisas e eu entro na bad por causa da pessoa e ela nem fez nada”."))
P59 = p("O meme apresenta, na capa do livro, uma síntese bem-humorada do conflito gerador do enredo desenvolvido na obra <em>Dom Casmurro</em>. Nesta obra, o personagem principal passa a suspeitar de uma possível traição da esposa, Capitu, com o amigo, Escobar. Essa suspeita começa a partir de um único olhar dela, sem que haja provas de sua infidelidade.",
        "Dentro desse contexto, para gerar o humor, o meme se vale")

Q = {
1: {"materia": "Biologia", "assunto": "Evolução", "tags": ["darwinismo", "hereditariedade"],
    "explicacao": "<p>Darwin explicou a seleção natural, mas não sabia <strong>como as características surgiam nem como eram herdadas</strong>: a genética de Mendel só foi redescoberta em 1900, e as mutações vieram depois. Essa lacuna foi uma das grandes críticas à teoria. Alternativa <strong>D</strong>.</p><p>A geração espontânea e a eliminação de caracteres adquiridos não fazem parte do darwinismo (A). Darwin não usou os trabalhos de Mendel, que ficaram esquecidos na época (B). As mutações genéticas não eram conhecidas no século XIX (C). A herança dos caracteres adquiridos é ideia de Lamarck, não de Lineu, e não foi a crítica feita a Darwin (E).</p>"},
2: {"materia": "Biologia", "assunto": "Fisiologia humana", "tags": ["sistema circulatório", "atividade física"],
    "explicacao": "<p>O texto diz que a atividade física aumenta a resposta do sistema nervoso <strong>parassimpático</strong> ao longo do dia, o que reduz a frequência cardíaca e a pressão arterial em repouso. Alternativa <strong>C</strong>.</p><p>O exercício melhora os níveis de colesterol, não os aumenta (A). Os músculos ativos consomem mais glicose, não menos (B). A atividade física queima calorias e reduz a gordura corporal (D). Quem se exercita tem marcadores inflamatórios mais baixos, não mais altos (E).</p>"},
3: {"materia": "Biologia", "assunto": "Doenças e saúde", "tags": ["cólera", "bactérias", "saneamento básico"],
    "explicacao": "<p>O cólera é causado pela bactéria <em>Vibrio cholerae</em>, transmitida por água e alimentos contaminados por fezes, como sugere o trecho de <em>O Cortiço</em>. Alternativa <strong>D</strong>.</p><p>Vírus causam doenças como gripe e dengue (A). Fungos causam micoses (B). Vermes causam verminoses, como a ascaridíase (C). Protozoários causam doenças como a malária e a doença de Chagas (E).</p>"},
4: {"materia": "Biologia", "assunto": "Biotecnologia", "tags": ["edição genômica", "vitamina D"],
    "trocar": [("<em>“Biofortified tomatoes provide a new route </em> <em>to Vitamina D sufficiency”.</em>", "“<em>Biofortified tomatoes provide a new route to Vitamina D sufficiency</em>”.")],
    "explicacao": "<p>Os cientistas desligaram o gene da enzima que destruía a provitamina D3, para que ela se acumule no tomate maduro e vire vitamina D3 com a luz. O objetivo é oferecer uma <strong>fonte vegetal de vitamina D</strong> e combater a deficiência desse micronutriente. Alternativa <strong>C</strong>.</p><p>O texto não fala de obesidade infantil (A). Expor o tomate ao sol converte a provitamina em vitamina D3; não aumenta a produção de provitamina (B). A provitamina D3 não vira enzima, e o tomate não serve para ajudar a digestão (D). A pesquisa tirou da planta a substância que ela usava para se defender, ou seja, não reforçou a sua defesa (E).</p>"},
5: {"materia": "Biologia", "assunto": "Citologia", "tags": ["células-tronco"],
    "explicacao": "<p>As células-tronco adultas são <strong>multipotentes</strong>: diferenciam-se apenas em alguns tipos de célula, em geral os do tecido onde estão, como na medula óssea ou na pele. Alternativa <strong>B</strong>.</p><p>O texto diz que a quantidade de células-tronco diminui com o envelhecimento (A). As pluripotentes são as do embrião, não as de órgãos como fígado e pele (C). Quem atua no reparo dos tecidos ao longo da vida são as multipotentes (D). Só as pluripotentes podem originar qualquer tipo celular (E).</p>"},
6: {"materia": "Biologia", "assunto": "Ecologia", "tags": MULTI + ["Cerrado", "biomas brasileiros"],
    "enunciado": enun(R, 6, quebras=["Dentre as muitas plantas", "A alternativa que apresenta"]),
    "trocar_alt": [("E", (" <strong>Leia o texto para responder às questões 07 e 08.</strong>", ""))],
    "explicacao": "<p>No Cerrado, a seca dura meses. Raízes muito profundas, como as do barbatimão citado no texto, alcançam a <strong>água do lençol freático</strong> e mantêm a planta viva na estação seca. Alternativa <strong>B</strong>.</p><p>A perda de folhas na seca reduz a perda de água; nada tem a ver com evitar polinizadores, que são úteis à planta (A). A casca grossa e suberosa protege do fogo e da perda de água, não absorve umidade do ar (C). Os galhos retorcidos estão ligados ao fogo e ao solo pobre e ácido; “falta de gravidade no solo” não existe (D). Estômatos ficam nas folhas e servem às trocas gasosas, não a guardar reservas (E).</p>"},
7: {"materia": "Matemática", "assunto": "Matrizes", "tags": MULTI + ["Grécia Antiga"],
    "enunciado": PERCY + p("A matriz \\(A = (a_{ij})_{3\\times 3}\\) é tal que",
                           "\\[a_{ij} = \\begin{cases} c_j, & \\text{se } i = 1 \\\\ c_{j+1}, & \\text{se } i = 2 \\\\ h_j, & \\text{se } i = 3 \\end{cases}\\]",
                           "em que:")
                 + ul("\\(c_1\\), \\(c_2\\), \\(c_3\\) e \\(c_4\\) são os quatro números das coordenadas do texto, na ordem em que aparecem;",
                      "\\(h_j\\), com \\(j\\) variando de 1 a 3, são afirmações sobre a Grécia Antiga tais que \\(h_j = 1\\) se ela for verdadeira, e \\(h_j = 0\\) se ela for falsa:"
                      + ul("\\(h_1\\): A navegação favoreceu as trocas comerciais e os contatos culturais entre os gregos e outros povos do Mediterrâneo.",
                           "\\(h_2\\): A expansão grega pelo Mediterrâneo resultou na fundação de colônias que, apesar dos vínculos culturais com suas cidades de origem, possuíam autonomia política.",
                           "\\(h_3\\): A expansão marítima foi conduzida por um Estado Grego unificado, que exercia autoridade política sobre as diferentes pólis."))
                 + p("Nessas condições, \\(a_{11} + a_{22} + a_{33}\\) é igual a"),
    "explicacao": "<p>Os números são \\(c_1 = 30\\), \\(c_2 = 31\\), \\(c_3 = 75\\) e \\(c_4 = 12\\). Então \\(a_{11} = c_1 = 30\\) e \\(a_{22} = c_{2+1} = c_3 = 75\\). Já \\(a_{33} = h_3\\): a Grécia Antiga nunca foi um Estado unificado, cada pólis era independente, então \\(h_3\\) é falsa e vale 0. A soma é 30 + 75 + 0 = <strong>105</strong>. Alternativa <strong>D</strong>.</p><p>106 (E) aparece quem considera \\(h_3\\) verdadeira. 61 (A) vem de usar \\(a_{22} = c_2 = 31\\), esquecendo o “\\(j+1\\)”, e 62 (B), do mesmo engano com \\(h_3 = 1\\). 87 (C) vem de usar \\(a_{22} = c_3\\) e \\(a_{11} = c_4 = 12\\), em vez de \\(c_1\\).</p>"},
8: {"materia": "Matemática", "assunto": "Geometria analítica", "tags": ["plano cartesiano", "módulo"],
    "enunciado": PERCY + p("Considere os números do texto. Para representar a localização do Mar de Monstros em um plano cartesiano, deseja-se construir um ponto \\(P\\) de tal forma que suas coordenadas sejam:")
                 + ul("a abscissa correspondente à diferença entre o maior e o menor dos quatro números; e",
                      "a ordenada correspondente ao valor absoluto da diferença entre os dois números restantes.")
                 + p("Nessas condições, as coordenadas do ponto \\(P\\) são"),
    "explicacao": "<p>O maior número é 75 e o menor é 12: a abscissa é 75 − 12 = 63. Sobram 30 e 31, e \\(|30 - 31| = 1\\) é a ordenada. Então \\(P = (63;\\ 1)\\). Alternativa <strong>E</strong>.</p><p>(1; 63) (A) troca a abscissa pela ordenada. (63; 19) (C) usa 31 − 12, e não a diferença entre os dois números restantes. (45; 19) (B) e (19; 45) (D) vêm de subtrair pares de números que não são os pedidos (75 − 30 e 31 − 12).</p>"},
9: {"materia": "Matemática", "assunto": "Razão e proporção", "tags": ["tabela"],
    "enunciado": VERNE + P9,
    "explicacao": "<p>O total previsto é de 80 dias, e um quarto disso é 20 dias. De Londres a Bombaim são 7 + 13 = <strong>20 dias</strong>. Alternativa <strong>A</strong>.</p><p>De Bombaim a Hong Kong são 3 + 13 = 16 dias (B). De Calcutá a Yokohama são 13 + 6 = 19 dias (C). De Hong Kong a São Francisco são 6 + 22 = 28 dias (D). De São Francisco a Londres são 7 + 9 = 16 dias (E).</p>"},
10: {"materia": "Matemática", "assunto": "Estatística", "tags": ["média ponderada"], "retificada": True,
     "enunciado": p("Na área de Logística, conhecer o tempo médio de um cronograma auxilia na previsão de prazos e na avaliação da viabilidade da rota escolhida.",
                    "Como parte de um estudo, um grupo de alunos do curso de Logística da Fatec vai avaliar a confiabilidade do tempo previsto pelo cronograma de viagem apresentado no quadro.",
                    "Para essa análise, foram atribuídos pesos aos trechos de acordo com o meio de transporte utilizado:")
                  + ul("peso 3 para os trechos realizados apenas por trem;", "peso 2 para os realizados apenas por navio; e", "peso 1 para os realizados pela combinação de trem e navio.")
                  + p("Considerando os tempos previstos apresentados na tabela e os pesos atribuídos a cada tipo de transporte, a média ponderada, em dias, dos tempos previstos para a realização dos trechos da viagem é mais próxima de"),
     "apoio_de": (9, P9),
     "explicacao": "<p>Trechos só de trem (peso 3): 3 e 7 dias. Só de navio (peso 2): 13, 13, 6 e 22 dias. Navio e trem (peso 1): 7 e 9 dias. Soma ponderada: 3 · (3 + 7) + 2 · (13 + 13 + 6 + 22) + 1 · (7 + 9) = 30 + 108 + 16 = 154. Soma dos pesos: 2 · 3 + 4 · 2 + 2 · 1 = 16. Média: 154 ÷ 16 ≈ 9,6, mais próxima de <strong>10</strong>. Alternativa <strong>B</strong>.</p><p>O gabarito oficial foi retificado para B. 20 (D) aparece para quem divide a soma ponderada pelo número de trechos (154 ÷ 8 ≈ 19), e não pela soma dos pesos. 5 (A), 15 (C) e 25 (E) não saem dos dados do quadro.</p>"},
11: {"materia": "Matemática", "assunto": "Porcentagem",
     "enunciado": p("Em que porcentagem, nesse cronograma, o trem é utilizado como único meio de transporte?"),
     "apoio_de": (9, P9),
     "explicacao": "<p>Só de trem são os trechos de Bombaim a Calcutá (3 dias) e de São Francisco a Nova York (7 dias): 10 dias de 80, ou 10 ÷ 80 = <strong>12,5%</strong>. Alternativa <strong>C</strong>.</p><p>8,75% (B) corresponde a 7 dias de 80, só um dos trechos. 5% (A) é 4 dias. 16,25% (D) é 13 dias, um único trecho de navio. 20% (E) é 16 dias, o total dos trechos que combinam navio e trem.</p>"},
12: {"materia": "Matemática", "assunto": "Operações e problemas", "tags": ["números naturais"],
     "explicacao": "<p>O número do texto é 19 (os tons do branco). Somando os quadrados dos algarismos: \\(1^2 + 9^2 = 82\\); \\(8^2 + 2^2 = 68\\); \\(6^2 + 8^2 = 100\\); \\(1^2 + 0^2 + 0^2 = 1\\). Chegou a 1, então 19 é um número <strong>feliz</strong>. Alternativa <strong>A</strong>.</p><p>\\(19^2 = 361\\) não termina em 19, então não é automórfico (B). 1 + 9 = 10, e 19 não é divisível por 10, então não é de Harshad (C). \\(1^2 + 9^2 = 82 \\ne 19\\), então não é narcisista (D). 19 é primo: seu único divisor menor que ele é 1, então não é perfeito (E).</p>"},
13: {"materia": "Matemática", "assunto": "Geometria plana", "tags": ["ângulos", "relógio"],
     "enunciado": HEART + P13, "imagens": HEART_IMG,
     "alternativas": alts("15°.", "30°.", "45°.", "60°.", "90°."),
     "explicacao": "<p>Nick diz que ainda restam uns 15 minutos de treino. Às 10h45 mais 15 minutos, o relógio marca 11h00: o ponteiro dos minutos está no 12 e o das horas no 11. Cada hora do mostrador vale 360° ÷ 12 = 30°, então o menor ângulo é <strong>30°</strong>. Alternativa <strong>B</strong>.</p><p>15° (A) é o ângulo de meia hora no mostrador. 45° (C), 60° (D) e 90° (E) correspondem a 1,5, 2 e 3 “horas” de distância entre os ponteiros, o que não ocorre às 11h00.</p>"},
14: {"materia": "Matemática", "assunto": "Probabilidade", "tags": ["probabilidade condicional"],
     "enunciado": p("Imagine que, entre todas as palavras presentes no diálogo, uma delas seja escolhida aleatoriamente. Se a palavra escolhida contém a letra “<strong>t</strong>”, qual é a probabilidade de ela pertencer a uma fala de Nick?"),
     "apoio_de": (13, P13),
     "alternativas": alts(frac(8, 9), frac(8, 15), frac(9, 16), frac(1, 15), frac(1, 9)),
     "explicacao": "<p>Palavras com “t” nas falas de Nick: “então”, “treinamos”, “pontos”, “temos”, “minutos”, “então”, “tentar” e “tackle”, 8 ao todo. Na fala de Charlie, só “Tackle”. Das 9 palavras com “t”, 8 são de Nick: \\(\\frac{8}{9}\\). Alternativa <strong>A</strong>.</p><p>\\(\\frac{1}{9}\\) (E) é a chance de a palavra ser de Charlie. \\(\\frac{8}{15}\\) (B) e \\(\\frac{9}{16}\\) (C) dividem pelo número errado de palavras, e \\(\\frac{1}{15}\\) (D) também. Como a palavra já tem “t”, o total são só as 9 palavras com essa letra.</p>"},
15: {"materia": "Matemática", "assunto": "Função logarítmica", "tags": ["logaritmo natural"], "retificada": True,
     "enunciado": p("No livro <em>Grande Sertão: Veredas</em>, de João Guimarães Rosa, a água marca a paisagem, como expresso no trecho: “meu, em belo, é o Urucuia – paz das águas... É vida!”.",
                    "Entretanto, para além das águas que afloram e percorrem a paisagem, a região também abriga reservas subterrâneas, armazenadas em aquíferos como o Sistema Aquífero Urucuia. Nesse sentido, a crescente utilização dessas reservas subterrâneas tem impulsionado a perfuração de poços destinados a usos diversos. Assim, por vezes, é necessário analisar a taxa de bombeamento do poço (\\(Q\\)), o que pode demandar o emprego da equação de Thiem:",
                    "\\[Q = \\frac{2\\pi T\\,(h_1 - h_2)}{\\log_e (r_2 \\div r_1)}\\]",
                    "em que \\(T\\) é a transmissividade do aquífero, \\(h_1\\) e \\(h_2\\) são as alturas do nível de água em dois pontos de observação diferentes, respectivamente, às distâncias \\(r_1\\) e \\(r_2\\) do poço.",
                    "Considere que: \\(T = 2{,}0 \\times 10^{-3}\\ \\text{m}^2/\\text{s}\\), \\(h_1 - h_2 = 5\\ \\text{m}\\) e \\(r_2 \\div r_1 = e^2\\).",
                    "Nessas condições, a taxa de bombeamento do poço é, aproximadamente,"),
     "alternativas": {l: f"\\({k}\\pi \\times 10^{{-3}}\\ \\text{{m}}^3/\\text{{s}}\\)." for l, k in zip("ABCDE", ["20", "10", "5", "3", "2"])},
     "explicacao": "<p>Como \\(\\log_e e^2 = 2\\), temos \\(Q = \\dfrac{2\\pi \\cdot 2{,}0 \\times 10^{-3} \\cdot 5}{2} = 10\\pi \\times 10^{-3}\\ \\text{m}^3/\\text{s}\\). Alternativa <strong>B</strong>.</p><p>O gabarito oficial foi retificado para B. \\(20\\pi \\times 10^{-3}\\) (A) esquece de dividir por \\(\\log_e e^2 = 2\\). \\(5\\pi \\times 10^{-3}\\) (C) divide por 4, como se o logaritmo valesse 4. \\(3\\pi\\) (D) e \\(2\\pi \\times 10^{-3}\\) (E) não saem da fórmula com esses dados.</p>"},
16: {"materia": "Geografia", "assunto": "Urbanização", "tags": ["segregação socioespacial", "saneamento básico"],
     "explicacao": "<p>O trecho mostra dezenas de moradores disputando as poucas bicas de água do cortiço. Isso revela a <strong>precariedade do saneamento</strong> e a segregação dos pobres em habitações coletivas no Rio de Janeiro do fim do século XIX. Alternativa <strong>E</strong>.</p><p>Não havia planejamento sanitarista nem água encanada para todos; o texto mostra o oposto (A). A cena é de aglomeração e falta de recursos, não de cidade sustentável (B). Os cortiços cresceram pela falta de políticas de habitação após a abolição, não pelo sucesso delas (C). A informatização das fábricas é muito posterior ao século XIX (D).</p>"},
17: {"materia": "Geografia", "assunto": "Agropecuária", "tags": ["cacau", "concentração fundiária"],
     "trocar": [("São Paulo:</p><p class=\"apoio\">Livraria", "São Paulo: Livraria")],
     "explicacao": "<p><em>Gabriela, Cravo e Canela</em> se passa em <strong>Ilhéus, no sul da Bahia</strong>, onde o cacau substituiu lavouras antigas no início do século XX. A expansão veio com disputas violentas pela posse da terra, grilagem e concentração fundiária. Alternativa <strong>D</strong>.</p><p>O Recôncavo é região de cana-de-açúcar, e o texto não fala de indústrias (A). O Oeste Paulista foi área de café, não de cacau (B). O sertão nordestino é semiárido e não é região de cacau (C). O Vale do Paraíba foi área de café, e não há “solo cacaueiro” ali (E).</p>"},
18: {"materia": "Geografia", "assunto": "Agropecuária", "tags": ["concentração fundiária", "questão agrária"],
     "explicacao": "<p>O narrador pergunta por que a família que mora, planta e colhe na terra não é dona dela, enquanto os Peixoto, que nem moram na fazenda, são. É a contradição entre a <strong>função social da terra</strong> e a concentração fundiária. Alternativa <strong>E</strong>.</p><p>O texto mostra trabalhadores sem a posse da terra, não pequenos proprietários (A). Os vínculos informais no campo não foram extintos (B). A reforma agrária no Brasil foi limitada e não distribuiu os latifúndios (C). O trecho não fala de máquinas nem de modernização (D).</p>"},
19: {"materia": "Geografia", "assunto": "Hidrografia", "tags": ["Europa", "rios"],
     "explicacao": "<p>O Danúbio <strong>nasce na Floresta Negra, na Alemanha</strong>, atravessa capitais como Viena e Budapeste e deságua no Mar Negro, num delta entre a Romênia e a Ucrânia. É uma via importante de transporte de cargas. Alternativa <strong>B</strong>.</p><p>O rio mais extenso da Europa, que corre pela Rússia até o Mar Cáspio, é o Volga (A). O Danúbio não passa pela França nem pelo Reino Unido (C). O rio que cruza a Península Ibérica até o Atlântico é o Tejo, entre outros (D). O rio que nasce nos Alpes suíços e corre para o Mar do Norte, na fronteira entre França e Alemanha, é o Reno (E).</p>"},
20: {"materia": "Geografia", "assunto": "Espaço urbano", "tags": ["produção do espaço urbano", "memória"],
     "explicacao": "<p>O Estado demoliu o presídio para expandir o metrô: o investimento em mobilidade e fluxos venceu a preservação de um lugar de memória da ditadura. É um exemplo da <strong>produção do espaço urbano</strong>. Alternativa <strong>B</strong>.</p><p>Presídios não se concentram em núcleos de alta renda, e o texto não fala de divisão entre fábricas e bairros ricos (A). Conurbação é o encontro das manchas urbanas de cidades vizinhas, não crescimento vertical (C). Gentrificação é a valorização de uma área que expulsa os moradores mais pobres (D). O texto não fala de ilhas de calor nem de plantio de árvores (E).</p>"},
21: {"materia": "Física", "assunto": "Termologia", "tags": MULTI + ["estrutura da Terra", "calor interno"],
     "explicacao": "<p>O interior da Terra é quente por dois motivos: o calor que restou da <strong>formação do planeta</strong> e o liberado pelo <strong>decaimento de elementos radioativos</strong>, como urânio, tório e potássio. Alternativa <strong>A</strong>.</p><p>A radiação solar aquece só a superfície, não o manto (B). O núcleo é de ferro e níquel, não de água (C). O calor sobe pelo interior por condução e convecção; não há vácuo dentro da Terra (D). As camadas têm temperaturas muito diferentes, e a Terra troca energia com o espaço, então não é um sistema isolado (E).</p>"},
22: {"materia": "Química", "assunto": "Química orgânica", "tags": ["cadeia carbônica", "cetonas"],
     "enunciado": p("Leia um trecho do conto <em>Primas de Sapucaia</em> para responder à questão.")
                  + apoio("Felizes os cães, que pelo faro dão com os amigos!")
                  + fonte("ASSIS, Machado de. <em>Histórias sem data.</em> Rio de Janeiro: B. L. Garnier, 1884, p. 136. Adaptado.")
                  + p("No conto, o narrador, após perder uma mulher de vista, inveja a capacidade dos cães de localizar pessoas pelo olfato. Esses animais conseguem reconhecer uma pessoa pela mistura de compostos orgânicos voláteis que ela libera continuamente.",
                      "A figura representa a fórmula estrutural da 6–metil–hept–5–en–2–ona, um dos compostos orgânicos voláteis encontrados no odor da pele humana.")
                  + "[[fig:1]]" + p("Considerando a fórmula estrutural apresentada, é correto afirmar que esse composto é"),
     "imagens": figs(("q22", "Fórmula estrutural em linhas (bastão) da 6-metil-hept-5-en-2-ona: uma cadeia em zigue-zague de sete carbonos, com um oxigênio ligado por dupla ligação ao segundo carbono, uma dupla ligação entre o quinto e o sexto carbonos e um grupo metil ramificado no sexto carbono.")),
     "explicacao": "<p>O composto tem um oxigênio (grupo carbonila de cetona), então é <strong>oxigenado</strong>. O próprio nome indica a cadeia principal: “hept” significa <strong>7 carbonos</strong>; o metil é uma ramificação. Alternativa <strong>D</strong>.</p><p>Não há nitrogênio na fórmula (A) nem halogênio (B). Com 6 carbonos a cadeia seria “hex” (C). 8 é o total de carbonos contando o metil, que não faz parte da cadeia principal (E).</p>"},
23: {"materia": "Química", "assunto": "Termoquímica", "tags": ["entalpia", "mudança de estado"],
     "enunciado": p("Leia o trecho do livro <em>Ensaio sobre a cegueira</em>, de José Saramago, para responder à questão.")
                  + apoio("… uma chuvinha miúda, ao princípio nem conseguia chegar ao chão esbraseado, transformava-se logo em vapor.")
                  + fonte("SARAMAGO, José. <em>Ensaio sobre a cegueira</em>. São Paulo: Companhia das Letras, 1995. p. 124.")
                  + p("A equação termoquímica representa a transformação que ocorre e a quantidade de energia absorvida por 1 mol de água nesse processo:",
                      "\\[\\text{H}_2\\text{O}(\\ell) \\rightarrow \\text{H}_2\\text{O(g)} \\qquad \\Delta H = +40{,}7\\ \\text{kJ/mol}\\]",
                      "Considere que 270 g de água líquida sejam completamente vaporizados ao entrar em contato com os escombros.",
                      "A quantidade de energia absorvida pela água nesse processo, em kJ, é (Dado: massa molar da água: 18 g/mol)"),
     "explicacao": "<p>270 g ÷ 18 g/mol = 15 mol de água. Cada mol absorve 40,7 kJ: 15 · 40,7 = <strong>610,5 kJ</strong>. Alternativa <strong>B</strong>.</p><p>407,0 kJ (A) corresponde a 10 mol. 715,1 (C), 814,8 (D) e 907,9 kJ (E) não saem de 15 mol; 814 kJ, por exemplo, seria o valor de 20 mol.</p>"},
24: {"materia": "Química", "assunto": "Tabela periódica", "tags": ["famílias", "camada de valência"],
     "enunciado": TABELA_P + P24, "imagens": TABELA_IMG,
     "explicacao": "<p>Cloro, bromo e iodo estão na mesma família (17); estrôncio, cálcio e bário, na 2; selênio, enxofre e telúrio, na 16. Elementos da mesma família têm o <strong>mesmo número de elétrons na camada de valência</strong>, o que explica propriedades químicas parecidas. Alternativa <strong>C</strong>.</p><p>Cada elemento tem um número atômico diferente (A), e com ele uma carga nuclear diferente (D). O número de camadas é igual no mesmo período, não na mesma família (B). O número de nêutrons varia e não define as propriedades químicas (E).</p>"},
25: {"materia": "Química", "assunto": "Tabela periódica", "tags": ["raio atômico", "propriedades periódicas"],
     "enunciado": p("Com base nas posições dos elementos na tabela periódica, pode-se prever que, entre os elementos mencionados no texto, aquele que apresenta maior raio atômico é o"),
     "apoio_de": (24, P24),
     "explicacao": "<p>O raio atômico cresce de cima para baixo na família (mais camadas) e da direita para a esquerda no período. O <strong>bário</strong> está no 6º período e na família 2, à esquerda: tem o maior raio entre os citados. Alternativa <strong>D</strong>.</p><p>Cloro (A) e enxofre (C) estão no 3º período e à direita, com raios pequenos. Bromo (B) está no 4º período, também à direita. Cálcio (E) é da mesma família do bário, mas está no 4º período, com menos camadas.</p>"},
26: {"materia": "Química", "assunto": "Estequiometria",
     "enunciado": POE + P26,
     "explicacao": "<p>A proporção é de 1 mol de Ca(OH)<sub>2</sub> para 1 mol de CO<sub>2</sub>. Em 7,4 kg = 7 400 g de Ca(OH)<sub>2</sub> há 7 400 ÷ 74 = 100 mol. Logo reagem 100 mol de CO<sub>2</sub>: 100 · 44 = 4 400 g = <strong>4,4 kg</strong>. Alternativa <strong>C</strong>.</p><p>2,2 kg (A) é metade da massa certa, como se a proporção fosse 2 para 1. 4,0 kg (B) seria a massa de 100 mol de outra substância, com massa molar 40. 7,4 kg (D) repete a massa de Ca(OH)<sub>2</sub>, e 9,0 kg (E) não sai da proporção.</p>"},
27: {"materia": "Química", "assunto": "Ligações químicas", "tags": MULTI + ["fórmula estrutural", "amônia"],
     "enunciado": POE + p("Assinale a alternativa que contém a fórmula estrutural da substância descrita no texto que é liberada na carcaça.",
                          "(Dados os números atômicos: H (Z = 1); C (Z = 6); N (Z = 7); O (Z = 8); e Cℓ (Z = 17).)"),
     "imagens": figs(("q27a", "Fórmula de Lewis H–Cl: um hidrogênio ligado a um cloro, que tem três pares de elétrons livres."),
                     ("q27b", "Fórmula de Lewis da água: um oxigênio com dois pares de elétrons livres, ligado a dois hidrogênios, em forma angular."),
                     ("q27c", "Fórmula de Lewis O=C=O: um carbono com duas ligações duplas, uma para cada oxigênio; cada oxigênio tem dois pares de elétrons livres."),
                     ("q27d", "Fórmula de Lewis da amônia: um nitrogênio com um par de elétrons livres, ligado a três hidrogênios, em forma de pirâmide."),
                     ("q27e", "Fórmula estrutural do metano: um carbono no centro, ligado a quatro hidrogênios.")),
     "alternativas": {l: f"[[fig:{i}]]" for i, l in enumerate("ABCDE", 1)},
     "explicacao": "<p>O texto em inglês fala em “the <strong>ammonia</strong> from the carcass”: a amônia liberada pela carcaça. A amônia é NH<sub>3</sub>, um nitrogênio ligado a três hidrogênios, com um par de elétrons livres. Alternativa <strong>D</strong>.</p><p>H–Cl é o cloreto de hidrogênio (A). H<sub>2</sub>O é a água (B). O=C=O é o gás carbônico, que aparece na questão anterior, mas não no texto (C). CH<sub>4</sub> é o metano (E).</p>"},
28: {"materia": "Inglês", "assunto": "Interpretação de texto",
     "explicacao": "<p>Maya Angelou diz que a vida não se mede pelo número de vezes que respiramos, mas pelos momentos que “nos tiram o fôlego” (“take our breath away”), ou seja, que nos emocionam. A vida se mede <strong>pelas emoções que sentimos</strong>. Alternativa <strong>E</strong>.</p><p>A citação não fala de promessas (A), doenças (B), dúvidas (C) nem trabalhos (D).</p>"},
29: {"materia": "Inglês", "assunto": "Interpretação de texto",
     "trocar": [("of either merit or sense.</p>", "of either merit or sense.</p>" + fonte("AUSTEN, Jane. <em>Pride and Prejudice</em>. Middlesex: Penguin Books, 1972. pp. 173-174."))],
     "explicacao": "<p>Elizabeth diz que ama poucas pessoas, que quanto mais conhece o mundo mais insatisfeita fica e que se pode confiar pouco na aparência de mérito ou juízo das pessoas (“the little dependence that can be placed”). Ela está <strong>desgostosa com as pessoas por não serem confiáveis</strong>. Alternativa <strong>A</strong>.</p><p>O trecho não fala de casamento (B). Ela diz o contrário de poder contar com as pessoas (C) e de confiar no caráter delas (E). Não menciona a falta de um grande amor (D).</p>"},
30: {"materia": "Inglês", "assunto": "Interpretação de texto", "tags": ["charge", "distopia"],
     "enunciado": p("<strong>“Can you give me a hand moving these?”</strong>") + "[[fig:1]]" + url("https://tinyurl.com/4mc9tb3w", "19.09.2026", "")
                  + p("A partir da charge, podemos inferir que os livros “distópicos”, nas mãos da personagem, são"),
     "imagens": figs(("q30", "Charge de Joe Dator numa livraria, com duas estantes: “Fiction” (ficção) e “Nonfiction” (não ficção). Uma funcionária carrega uma pilha de livros distópicos (1984, The Handmaid’s Tale, Fahrenheit 451, A Clockwork Orange, Brave New World, The Trial, The Hunger Games, The Road e Planet of the Apes) e pede ajuda a um colega, que está diante da estante de não ficção. A legenda é a pergunta dela: “Can you give me a hand moving these?”.")),
     "explicacao": "<p>A funcionária quer levar os livros distópicos da estante de ficção para a de não ficção. A piada é que essas ficções parecem cada vez mais com a realidade: são <strong>ficções muito ligadas à realidade atual</strong>. Alternativa <strong>E</strong>.</p><p>Os livros são romances, não relatos reais, e a charge não fala de público adolescente (A). Não são documentos históricos (B). A charge não os trata como contos fantásticos para entreter (C) nem como fábulas antigas (D).</p>"},
31: {"materia": "Inglês", "assunto": "Interpretação de texto", "tags": ["poema"],
     "enunciado": p("Leia o poema “Dreams”, de Langston Hughes.") + "[[fig:1]]"
                  + p("<strong>Glossário</strong> — <strong>Hold fast to:</strong> apegar-se a; <strong>Broken-winged:</strong> de asa quebrada; <strong>Barren field:</strong> campo estéril.")
                  + p("De acordo com o poema, sonhos são uma"),
     "imagens": figs(("q31", "Poema “Dreams”, de Langston Hughes, em oito versos curtos, em inglês, seguido do endereço da fonte. O eu lírico pede duas vezes que nos apeguemos aos sonhos. Se os sonhos morrem, a vida vira um pássaro de asa quebrada que não pode voar; quando os sonhos se vão, a vida vira um campo estéril, coberto de neve.")),
     "explicacao": "<p>O poema diz que sem sonhos a vida é um pássaro de asa quebrada, que não voa, e um campo estéril, congelado. Os sonhos são uma <strong>necessidade para termos vida e plenitude</strong>. Alternativa <strong>A</strong>.</p><p>O poema não fala de liberdade diante de incertezas (B). Os sonhos não atrapalham: é a falta deles que paralisa (C). A morte vem quando os sonhos se vão, não dos sonhos (D). O campo com neve é a imagem da vida sem sonhos, e é estéril, não bela (E).</p>"},
32: {"materia": "Inglês", "assunto": "Verbos", "tags": ["used to"],
     "enunciado": ORWELL + P32,
     "explicacao": "<p>“Used to” indica um hábito ou estado do passado que <strong>não acontece mais</strong>. Clover pergunta se os mandamentos são os mesmos que costumavam ser, desconfiando de que mudaram. Alternativa <strong>C</strong>.</p><p>“Used to” não indica continuidade (A), tendência (B) nem algo imutável (E). Algo feito costumeiramente no presente se diz com o presente simples ou com “be used to” (D).</p>"},
33: {"materia": "Inglês", "assunto": "Interpretação de texto", "tags": MULTI + ["Revolução Russa"],
     "enunciado": p("George Orwell, ao escrever o livro <em>Animal Farm</em> (Revolução dos Bichos), fez uma alegoria à Revolução Russa de 1917. Em ambas as revoluções – a dos Bichos e a Russa – havia o objetivo de se ter uma sociedade igualitária.",
                    "Pelo excerto, pode-se afirmar corretamente que"),
     "apoio_de": (32, P32),
     "explicacao": "<p>Os sete mandamentos viraram um só: “todos os animais são iguais, mas alguns são mais iguais que outros”. O <strong>ideal de igualdade foi corrompido</strong> pelos porcos, o grupo no poder, que passaram a ter privilégios, como fez a burocracia soviética. Alternativa <strong>B</strong>.</p><p>O excerto mostra que a igualdade não chegou (A e C). O texto não culpa os céticos (D). Os privilegiados não foram derrotados; um novo grupo privilegiado surgiu (E).</p>"},
34: {"materia": "Física", "assunto": "Termologia", "tags": ["máquinas térmicas", "segunda lei da termodinâmica"],
     "explicacao": "<p>Pela segunda lei da termodinâmica, nenhuma máquina térmica transforma todo o calor recebido em trabalho. Parte da energia é <strong>dissipada por atrito e vibrações e cedida à fonte fria</strong> (regiões de menor temperatura). Alternativa <strong>D</strong>.</p><p>Máquinas térmicas realizam trabalho; o vapor move os pistões (A). A energia química vira calor na combustão, e é esse calor que alimenta a máquina (B). A conservação da energia não impede transformar calor em trabalho (C). O calor não vira necessariamente energia potencial (E).</p>"},
35: {"materia": "Física", "assunto": "Óptica", "tags": ["espelho plano"],
     "explicacao": "<p>O espelho plano forma uma imagem <strong>do mesmo tamanho</strong> do objeto, <strong>direita</strong> (não fica de cabeça para baixo) e <strong>virtual</strong>, porque se forma atrás do espelho, no prolongamento dos raios. Alternativa <strong>B</strong>.</p><p>A imagem não é maior (A e C) nem invertida verticalmente (E); há só a troca entre direita e esquerda. Não é real, porque os raios não se cruzam de fato (C e D).</p>"},
36: {"materia": "Física", "assunto": "Movimento circular", "tags": MULTI + ["satélite geoestacionário", "latitude"],
     "enunciado": p("Leia o trecho do livro <em>O Fim da Infância</em>, de A. C. Clarke.")
                  + apoio("As grandes naves tinham vindo das incógnitas profundezas do espaço. (...) Durante seis dias, elas haviam flutuado, imóveis, sobre as cidades dos homens, sem dar a entender que sabiam da sua existência. (...) Não havia coincidência que pudesse ter levado aquelas possantes naves a pairar precisamente sobre Nova York, Londres, Paris, Moscou, Roma, Cidade do Cabo, Tóquio, Canberra…")
                  + url("https://tinyurl.com/yhyd9ph7", "02.09.2026", "")
                  + p("Apesar de as naves serem hologramas, o trecho deixa entender que se trata de naves posicionadas de forma geoestacionária, portanto, aproximadamente a 36 000 km de altitude e com órbita contida no plano do Equador, assim como alguns satélites artificiais.",
                      "Sobre a linha do Equador, em seu movimento de rotação, a Terra tem uma velocidade tangencial aproximada de 1 675 km/h (465 m/s), mas essa velocidade diminui à medida que a latitude aumenta. Isso é representado no gráfico pelas cidades citadas com maior e menor latitudes.")
                  + "[[fig:1]]"
                  + p("Considerando as informações apresentadas, é correto afirmar que o posicionamento de um objeto geoestacionário é possível se ele possuir"),
     "imagens": figs(("q36", "Gráfico “Velocidade tangencial da Terra por latitude”: no eixo horizontal, a latitude, de 0 a 90 graus; no vertical, a velocidade, de 0 a 1 800 km/h. A curva começa em 1 675 km/h na latitude 0 e cai até zero em 90°. Dois pontos marcados: Cidade do Cabo (34°; 1 389 km/h) e Moscou (56°; 937 km/h).")),
     "alternativas": alts("uma velocidade de rotação de 1 389 km/h na latitude de Moscou.",
                          "uma velocidade de rotação de 1 675 km/h na latitude da Cidade do Cabo.",
                          "uma velocidade menor que 937 km/h para latitudes abaixo de 60°.",
                          "a velocidade angular de rotação maior que 465 m/s em qualquer ponto em que está posicionado.",
                          "a mesma velocidade angular da Terra e uma altitude aproximada de 36 000 km no plano da latitude 0."),
     "explicacao": "<p>Um objeto geoestacionário fica parado em relação ao solo porque dá uma volta a cada 24 horas: tem a <strong>mesma velocidade angular da Terra</strong>. Isso só funciona numa órbita no plano do Equador (latitude 0), a cerca de 36 000 km de altitude. Alternativa <strong>E</strong>.</p><p>O gráfico mostra que 1 389 km/h é a velocidade na Cidade do Cabo, e não em Moscou (A), e 1 675 km/h é a do Equador, não a da Cidade do Cabo (B). A órbita geoestacionária não fica sobre outras latitudes, e o gráfico dá velocidades maiores que 937 km/h abaixo de 56° (C). Velocidade angular se mede em rad/s, não em m/s, e deve ser igual à da Terra, não maior (D).</p>"},
37: {"materia": "Física", "assunto": "Energia", "tags": ["transformação de energia", "energia eólica"],
     "explicacao": "<p>O vento tem <strong>energia cinética</strong>, que faz as hélices girarem (<strong>energia mecânica</strong> de rotação); o gerador transforma esse giro em <strong>energia elétrica</strong>. Alternativa <strong>C</strong>.</p><p>A energia elétrica é o fim do processo, não vira energia gravitacional (A). Não há energia química nem térmica num moinho de vento (B, D e E).</p>"},
38: {"materia": "Física", "assunto": "Cinemática", "tags": ["movimento uniforme", "referencial"],
     "explicacao": "<p>Durante a queda, a esfera mantém a velocidade horizontal do navio, 4,0 m/s, por inércia. Em 2,0 s, para quem está na margem, ela anda 4,0 · 2,0 = <strong>8,0 m</strong> na horizontal. Alternativa <strong>E</strong>.</p><p>0,5 m (A) e 1,0 m (B) vêm de dividir em vez de multiplicar. 2,0 m (C) é o tempo confundido com distância, e 4,0 m (D) é a distância percorrida em apenas 1 s.</p>"},
39: {"materia": "Física", "assunto": "Eletricidade", "tags": ["potência elétrica"],
     "trocar": [("<p><em>P = i </em>×<em> U</em></p>", "<p>\\(P = i \\times U\\)</p>")],
     "explicacao": "<p>10,0 mA = 0,010 A. Então \\(P = i \\times U = 0{,}010 \\times 100 = 1\\ \\text{W}\\). Alternativa <strong>A</strong>.</p><p>10 W (B) usa 0,1 A, e 100 W (C) usa 1 A. 1 000 W (D) multiplica 10 por 100 sem converter miliampères para ampères, e 10 000 W (E) erra ainda mais a conversão.</p>"},
40: {"materia": "História", "assunto": "Brasil Colônia", "tags": ["catequese", "povos indígenas"],
     "explicacao": "<p>Poti se ajoelha diante da cruz, é batizado e recebe um nome cristão e português. O trecho mostra a <strong>conversão dos indígenas</strong> e a expansão do cristianismo, uma prática central da colonização portuguesa. Alternativa <strong>E</strong>.</p><p>O batismo substitui a religião indígena, não a preserva (A). Poti passa a servir ao rei português, sem autonomia (B e D). A ação missionária andava junto com os interesses da Coroa (C).</p>"},
41: {"materia": "História", "assunto": "Brasil Império", "tags": ["abolicionismo", "Castro Alves"],
     "enunciado": verso("Senhor Deus dos desgraçados!", "Dizei-me vós, Senhor Deus!", "Se é loucura... se é verdade", "Tanto horror perante os céus?!",
                        "Ó mar! por que não apagas", "Co’a esponja de tuas vagas", "De teu manto este borrão?", "Astros! noites! tempestades!",
                        "Rolai das imensidades!", "Varrei os mares, tufão!")
                  + verso("Quem são estes desgraçados", "Que não encontram em vós", "Mais que o rir calmo da turba", "Que excita a fúria do algoz?", "[…]")
                  + fonte("ALVES, Castro. <em>O Navio Negreiro e outros poemas</em>. São Paulo: Melhoramentos, 2013. pp. 21-22.")
                  + p("A indignação expressa no poema aproxima a produção de Castro Alves ao movimento"),
     "alternativas": alts("republicano, que defendia a substituição da monarquia por um regime baseado na soberania popular.",
                          "federalista, que defendia a ampliação da autonomia das províncias diante do poder central do Império.",
                          "restaurador, que defendia o retorno de D. Pedro I e a recuperação de sua autoridade política no Brasil.",
                          "abolicionista, que defendia a extinção da escravidão e mobilizava diferentes setores da sociedade brasileira.",
                          "liberal, que defendia a ampliação das liberdades econômicas e a redução da intervenção do Estado na sociedade."),
     "explicacao": "<p>“O Navio Negreiro” denuncia o horror do tráfico de africanos escravizados. Castro Alves, o “poeta dos escravos”, ligou sua poesia ao movimento <strong>abolicionista</strong>. Alternativa <strong>D</strong>.</p><p>O poema não trata da forma de governo (A), da autonomia das províncias (B) nem da volta de D. Pedro I, cujo movimento restaurador acabou em 1834, antes da obra (C). Também não discute liberdades econômicas (E).</p>"},
42: {"materia": "História", "assunto": "Ditadura militar", "tags": ["censura", "exílio"],
     "enunciado": "[[fig:1]]" + p("O poema foi escrito em 1975, durante o exílio do autor em Buenos Aires.", "O contexto político em que a obra foi produzida foi marcado pela"),
     "imagens": figs(("q42", "Trecho de “Poema Sujo”, de Ferreira Gullar, em oito versos curtos, com palavras repetidas que sugerem escuridão e sufocamento, como “turvo”, “contra o muro” e “escuro”. Fonte: GULLAR, Ferreira. Poema Sujo. Rio de Janeiro: José Olympio, 2016. p. 31.")),
     "alternativas": alts("abertura democrática e pela realização de eleições presidenciais diretas.",
                          "manutenção das instituições democráticas e pela ampliação das liberdades de expressão.",
                          "censura, pela repressão política e pela restrição de direitos durante a ditadura civil-militar.",
                          "consolidação da democracia representativa e pela organização de partidos políticos.",
                          "descentralização do poder e pela autonomia política dos estados brasileiros."),
     "explicacao": "<p>Em 1975, o Brasil vivia a ditadura civil-militar (1964-1985), com <strong>censura, repressão e restrição de direitos</strong>. Gullar estava exilado justamente por perseguição política. Alternativa <strong>C</strong>.</p><p>As eleições diretas para presidente só voltaram em 1989 (A). As instituições democráticas e a liberdade de expressão estavam suprimidas (B). Havia bipartidarismo imposto (Arena e MDB), não democracia consolidada (D). O regime centralizou o poder, com governadores escolhidos de forma indireta (E).</p>"},
43: {"materia": "História", "assunto": "História contemporânea", "tags": ["Revolução Russa", "proletariado"],
     "trocar": [('<p class="apoio">de Janeiro: José Olympio, 2016. p. 31.</p>', "")],
     "explicacao": "<p>O trecho mostra o apito da fábrica chamando trabalhadores cansados, de mãos calejadas. É a <strong>formação de um proletariado urbano</strong> explorado, com a industrialização da Rússia, base das revoluções de 1905 e 1917. Alternativa <strong>B</strong>.</p><p>O texto mostra uma cidade industrial, não uma sociedade pouco afetada pela indústria (A e D). As condições eram duras, e não havia harmonia nas fábricas (C). O czarismo não integrou os trabalhadores nem ampliou seus direitos (E).</p>"},
44: {"materia": "História", "assunto": "Brasil República", "tags": ["seca", "migração"],
     "explicacao": "<p>As secas no sertão nordestino agravaram a fome e a pobreza e provocaram <strong>deslocamentos populacionais</strong>, como a retirada da família de Fabiano em <em>Vidas Secas</em>. Alternativa <strong>B</strong>.</p><p>As secas não industrializaram o Nordeste (A), cuja economia era agrária (D). A Primeira República não acabou com as migrações (C), e o problema continuou na Era Vargas e depois (E).</p>"},
45: {"materia": "História", "assunto": "Brasil República", "tags": MULTI + ["Primeira República", "literatura pré-modernista"],
     "explicacao": "<p>Policarpo é sincero a ponto de não entender que alguém diga uma coisa e pense outra: é uma personagem <strong>idealista e ingênua</strong>. Ao fazê-lo sofrer em meio à política da Primeira República, Lima Barreto critica as disputas e contradições dos republicanos. Alternativa <strong>A</strong>.</p><p>Policarpo não é cético nem indiferente, e a República retratada é cheia de conflitos, como a Revolta da Armada (B). Ele não é calculista nem dissimulado, e não havia ampla participação popular (C). Ele é patriota, não individualista, e as elites mandavam na política (D). Policarpo é nacionalista ao extremo, e o livro não mostra o fim das desigualdades (E).</p>"},
46: {"materia": "Raciocínio lógico", "assunto": "Lógica", "tags": ["argumento dedutivo", "silogismo"],
     "enunciado": ASIMOV + P46,
     "alternativas": alts("Todo robô deve proteger sua própria existência. O robô WALL-E pode desobedecer a ordens humanas. Logo, WALL-E é indestrutível.",
                          "Nenhum robô pode permitir que um ser humano sofra algum mal. O robô R2-D2 deve proteger a sua própria existência. Portanto, R2-D2 não deve se pôr em risco para salvar um ser humano.",
                          "Alguns robôs devem obedecer às ordens humanas. Todo robô não pode ferir um humano. Logo, alguns robôs devem se autodestruir para proteger humanos.",
                          "Nenhum robô pode ferir um ser humano. O robô T-800 deve proteger sua própria existência. Portanto, T-800 não deve obedecer a ordens humanas.",
                          "Todo robô não pode ferir um humano. O robô C3-PO recebeu a ordem de causar dano a um ser humano. Logo, C3-PO não deve obedecer à ordem."),
     "explicacao": "<p>Se nenhum robô pode ferir um humano e C3-PO recebeu a ordem de ferir um, então obedecer o faria violar a premissa. A conclusão de que <strong>C3-PO não deve obedecer</strong> decorre necessariamente das premissas (e bate com a 2ª Lei). Alternativa <strong>E</strong>.</p><p>Proteger a própria existência não torna um robô indestrutível (A). A premissa de não deixar um humano sofrer leva ao contrário da conclusão de R2-D2 (B). Da obrigação de não ferir humanos não decorre que algum robô deva se autodestruir (C). Proteger a própria existência não implica desobedecer a todas as ordens humanas (D).</p>"},
47: {"materia": "Raciocínio lógico", "assunto": "Lógica", "tags": ["conjuntos", "complementar"],
     "enunciado": p("Seja \\(U\\) o conjunto universo formado por todas as possíveis ações de um robô. Considere, ainda, os seguintes subconjuntos de \\(U\\):")
                  + ul("\\(A\\): ações realizadas em cumprimento a ordens humanas;", "\\(D\\): ações que causam danos a humanos; e",
                       "\\(X^c\\): é o complemento de \\(X\\) em relação a \\(U\\) (por exemplo, \\(D^c\\) indicaria ações que não causam danos a humanos).")
                  + p("Assinale a alternativa que apresenta a expressão correspondente ao conjunto das ações que podem ser realizadas por um robô em cumprimento à 2ª Lei."),
     "apoio_de": (46, P46),
     "alternativas": alts("\\(A \\cap D\\)", "\\(A \\cap D^c\\)", "\\(A^c \\cap D\\)", "\\(A^c \\cap D^c\\)", "\\((A \\cap D)^c\\)"),
     "explicacao": "<p>A 2ª Lei manda obedecer às ordens humanas (\\(A\\)), exceto quando a ordem causa dano a um humano. As ações permitidas são as que cumprem ordens <strong>e</strong> não causam danos: \\(A \\cap D^c\\). Alternativa <strong>B</strong>.</p><p>\\(A \\cap D\\) (A) são justamente as ordens que causam dano, proibidas pela 1ª Lei. \\(A^c \\cap D\\) (C) são danos fora de ordens, também proibidos. \\(A^c \\cap D^c\\) (D) são ações que não cumprem ordens, fora da 2ª Lei. \\((A \\cap D)^c\\) (E) inclui tudo o que não é ordem com dano, até ações que não cumprem ordem nenhuma.</p>"},
48: {"materia": "Raciocínio lógico", "assunto": "Análise combinatória", "tags": ["anagramas", "permutação com repetição"],
     "enunciado": p("Seja X o número de permutações distintas das letras do primeiro nome do autor citado no texto, e Y o número de permutações distintas das letras do sobrenome desse mesmo autor.", "Nessas condições, é correto afirmar que"),
     "apoio_de": (46, P46),
     "alternativas": alts("X + Y = 780.", "Y – X = 600.", "X × Y = 320.", "Y = 6X.", "X = 12Y."),
     "explicacao": "<p>ISAAC tem 5 letras com o A repetido duas vezes: \\(X = \\frac{5!}{2!} = 60\\). ASIMOV tem 6 letras diferentes: \\(Y = 6! = 720\\). Então X + Y = 60 + 720 = <strong>780</strong>. Alternativa <strong>A</strong>.</p><p>Y − X = 660, não 600 (B). X × Y = 43 200 (C). Y = 12X, não 6X (D). X é menor que Y, então X = 12Y é impossível (E).</p>"},
49: {"materia": "Raciocínio lógico", "assunto": "Lógica", "tags": ["ordenação"],
     "explicacao": "<p>O príncipe diz que o acendedor seria desprezado por todos os que conheceu antes: o rei, o vaidoso, o beberrão e o homem de negócios. E o próximo, o sexto planeta, era o do geógrafo. A ordem é: rei, vaidoso, beberrão, homem de negócios, acendedor e geógrafo. Ele conheceu o <strong>acendedor depois do homem de negócios</strong>. Alternativa <strong>D</strong>.</p><p>O beberrão veio antes do homem de negócios, na ordem do trecho (A). O vaidoso veio antes do acendedor (B). O geógrafo veio depois do acendedor (C) e de todos os demais (E).</p>"},
50: {"materia": "Raciocínio lógico", "assunto": "Sequências", "tags": ["progressão aritmética"],
     "enunciado": PREMIO + P50,
     "explicacao": "<p>O intervalo entre as duas premiações citadas é 2011 − 2003 = 8 anos. Quatro vezes isso dá 32 anos: 2011 + 32 = <strong>2043</strong>. Alternativa <strong>D</strong>.</p><p>2019 (A) soma só 8 anos. 2027 (B) soma 16, o dobro. 2035 (C) soma 24, o triplo. 2051 (E) soma 40, cinco vezes o intervalo.</p>"},
51: {"materia": "Matemática", "assunto": "Progressões", "tags": MULTI + ["reta numérica", "coesão"],
     "enunciado": p("Na reta numérica, as posições indicadas correspondem aos anos das edições do PLJS, em ordem crescente, a partir de 2003.") + "[[fig:1]]"
                  + p("Assinale a alternativa que apresenta, respectivamente, a informação retomada pelo termo “fato”, presente no texto, e a letra que ocupa a posição correspondente ao ano de 2011."),
     "apoio_de": (50, P50),
     "imagens": figs(("q51", "Reta numérica com nove posições igualmente espaçadas, marcadas pelas letras P, Q, R, S, T, U, V, X e Z. A primeira posição, P, corresponde a 2003; as demais estão em branco.")),
     "explicacao": "<p>“Fato que só voltou a ocorrer em 2011” retoma a <strong>premiação de uma mulher</strong>, citada logo antes. O prêmio é bienal: P = 2003, Q = 2005, R = 2007, S = 2009 e <strong>T = 2011</strong>. Alternativa <strong>C</strong>.</p><p>O Nobel de Saramago ocorreu uma vez só, em 1998, e não “voltou a ocorrer” (B e D). R é 2007 (A), e Z é 2019 (E).</p>"},
52: {"materia": "Português", "assunto": "Literatura", "tags": ["eu lírico", "interlocutor"],
     "enunciado": CASTRO + P52,
     "alternativas": alts("“quanto ante Deus vos mostrardes, / tereis um livro na mão:”.", "“o livro – esse audaz guerreiro / que conquista o mundo inteiro”.",
                          "“Eólo de pensamento, / que abrira a gruta dos ventos”.", "“Oh! Bendito o que semeia / livros... livros à mão cheia...”",
                          "“é germe – que faz a palma, / é chuva – que faz o mar.”"),
     "explicacao": "<p>Em “quanto ante Deus <strong>vos</strong> mostrardes, / <strong>tereis</strong> um livro na mão”, o pronome “vos” e o verbo na 2ª pessoa do plural mostram o eu lírico falando diretamente com os “Filhos do século das luzes”. Alternativa <strong>A</strong>.</p><p>As outras passagens descrevem o livro (B, C e E) ou quem o espalha (D) na 3ª pessoa, sem se dirigir a ninguém.</p>"},
53: {"materia": "Português", "assunto": "Interpretação de texto", "tags": ["poema"],
     "enunciado": p("De acordo com a passagem destacada no poema, os livros são"),
     "apoio_de": (52, P52),
     "alternativas": alts("poderosas armas usadas para enfrentar grandes batalhas.", "capazes de espalhar ideais que geram transformação social.",
                          "responsáveis por controlar o comportamento da população.", "criadores de informações que transformam o meio ambiente.",
                          "ferramentas efêmeras de construção do conhecimento."),
     "explicacao": "<p>Na passagem destacada, o livro é comparado a Éolo, que abriu a gruta dos ventos “donde a Igualdade voou”: os livros <strong>espalham ideais</strong>, como a igualdade, e transformam a sociedade. Alternativa <strong>B</strong>.</p><p>O poema chama o livro de guerreiro que vence “sem nunca ter Waterloo”, ou seja, sem batalhas de verdade (A). Os livros fazem o povo pensar, não o controlam (C). O mar e a palma são metáforas, não o meio ambiente (D). Os livros são apresentados como sementes duradouras, não efêmeras (E).</p>"},
54: {"materia": "Português", "assunto": "Literatura", "tags": ["Romantismo", "Condoreirismo"],
     "enunciado": p("O poema apresentado se relaciona ao Romantismo, movimento estético-literário caracterizado"),
     "apoio_de": (52, P52),
     "alternativas": alts("pela objetividade rigorosa e pela impessoalidade das descrições do mundo, perceptível em “E manda o povo pensar!”.",
                          "pela ruptura com a realidade e pela busca por verdades alcançáveis pelas sensações, como em “o livro caindo n’alma”.",
                          "pela preocupação com uso denotativo da linguagem e com a estrutura regular dos versos, como em “é germe – que faz a palma”.",
                          "pelo tom elevado da linguagem e pela idealização da realidade, como visível em “audaz guerreiro” e “conquistador do mundo inteiro”.",
                          "pelo contraste entre o rebaixamento do tema e pelo rebuscamento da linguagem, exemplificado em “quanto ante Deus vos mostrardes”."),
     "explicacao": "<p>A poesia condoreira de Castro Alves tem <strong>tom elevado e grandioso</strong> e idealiza o livro como “audaz guerreiro” que conquista o mundo. Alternativa <strong>D</strong>.</p><p>Objetividade e impessoalidade são marcas do Realismo e do Parnasianismo (A). A busca de verdades pelas sensações lembra o Simbolismo (B). “É germe – que faz a palma” é linguagem conotativa, figurada (C). O tema do poema é nobre, não rebaixado (E).</p>"},
55: {"materia": "Português", "assunto": "Conectivos", "tags": ["conjunções", "preposições"],
     "enunciado": CAROLINA + P55,
     "explicacao": "<p>“Preparei <strong>para</strong> sair” indica finalidade; “<strong>mas</strong> estava indisposta”, contraste; “<strong>porque</strong> o frio era demais”, causa; “<strong>Quando</strong> cheguei”, tempo. Alternativa <strong>C</strong>.</p><p>“Mas” não indica intensidade (A) nem conformidade (B). “Porque” sem acento, no meio da frase, não é interrogativo (A e E). “Para” não indica lugar (D) nem destino aqui (E), e “quando” indica tempo, não simultaneidade (D e E).</p>"},
56: {"materia": "Português", "assunto": "Interpretação de texto", "tags": ["diário"],
     "enunciado": p("A partir do contexto apresentado, é possível inferir que, para a narradora,"),
     "apoio_de": (55, P55),
     "explicacao": "<p>Mesmo cansada, catando papel no frio e cuidando dos filhos, Carolina escreve à tarde, lê antes de dormir e diz que o livro é “a melhor invenção do homem”. <strong>Ler e escrever têm lugar importante</strong> em sua vida, apesar das dificuldades. Alternativa <strong>E</strong>.</p><p>Ela diz que gosta de ler e não consegue dormir sem ler, então não é obrigação incômoda (A). Ela mesma lê e escreve, logo não são inacessíveis (B). O texto não compara os livros ao rádio ou à luz (C). Não há arrependimento algum (D).</p>"},
57: {"materia": "Português", "assunto": "Gêneros textuais", "tags": ["diário", "relato"],
     "enunciado": p("Sobre o texto, é correto afirmar que"),
     "apoio_de": (55, P55),
     "explicacao": "<p>O diário narra o dia a dia difícil da autora (catar papel, o frio, a falta de conforto) e termina com uma reflexão sobre o valor do livro. É um <strong>relato reflexivo</strong> dos embates do cotidiano. Alternativa <strong>B</strong>.</p><p>As ações pontuais estão no pretérito; o presente aparece em hábitos e opiniões, como “Não sei dormir sem ler” (A). Os desvios da norma (“As quatro e meia”, “radio”) são marcas da escrita da autora, não um questionamento da arte (C). Predominam frases curtas e coordenadas, não subordinadas (D). As poucas conjunções não quebram a coerência do texto (E).</p>"},
58: {"materia": "Geografia", "assunto": "Cartografia", "tags": MULTI + ["mapas", "poema"],
     "enunciado": "[[fig:1]]" + p("No poema, aborda-se o fato de o mapa"),
     "imagens": figs(("q58", "Poema “Mapa”, de Wislawa Szymborska, em duas estrofes, seguido do endereço da fonte. A primeira estrofe descreve o mapa: de um lado e outro do equador reina um silêncio manso, pontinhos pretos indicam onde vivem pessoas, valas comuns e ruínas não cabem nele, e as fronteiras quase não se veem. Na segunda, o eu lírico diz gostar dos mapas porque mentem, não mostram a dura verdade e, generosos, lhe apresentam um mundo que não é deste mundo.")),
     "alternativas": alts("representar tridimensionalmente a área territorial, sendo que, quanto maior a área, maior o nível de detalhamento das informações.",
                          "obedecer a regras incontestáveis da cartografia para manter a fidedignidade dos conceitos abordados, como o norte na parte superior.",
                          "exprimir a organização do espaço e os fenômenos político-sociais de forma reduzida e simbólica e, portanto, passível de distorção.",
                          "utilizar uma linguagem universal na expressão de seus conceitos, dispensando o uso de legendas em sua elaboração.",
                          "ser incapaz de expressar fenômenos sociais ou econômicos, já que se restringe à localização espacial de elementos físicos."),
     "explicacao": "<p>O poema diz que os mapas “mentem”: reduzem cidades a pontinhos e deixam de fora valas comuns e ruínas. O mapa representa o espaço de forma <strong>reduzida e simbólica</strong>, e por isso pode distorcer a realidade. Alternativa <strong>C</strong>.</p><p>Mapas são planos, e quanto maior a área representada, menor o detalhe (A). As convenções cartográficas, como o norte em cima, não são incontestáveis, e o poema não fala disso (B). Mapas precisam de legendas (D). Mapas podem representar fenômenos sociais e econômicos; o poema fala até de pessoas e fronteiras (E).</p>"},
59: {"materia": "Português", "assunto": "Interpretação de texto", "tags": ["meme", "humor", "Dom Casmurro"],
     "enunciado": MEME + P59, "imagens": MEME_IMG,
     "explicacao": "<p>O meme usa a <strong>linguagem informal</strong> da internet (“cria varias paranoias”, “entro na bad”) para resumir o ciúme de Bentinho, que desconfia de Capitu sem provas, como uma paranoia. Alternativa <strong>C</strong>.</p><p>O título na capa continua <em>Dom Casmurro</em>, sem tradução (A). O único termo estrangeiro (“bad”) não é o centro do humor, e o texto não é literário (B). A linguagem do meme é simples, e não complexa (D). A capa não traz imagem do protagonista substituída por uma autora (E).</p>"},
60: {"materia": "Português", "assunto": "Literatura", "tags": ["Dom Casmurro", "Machado de Assis"],
     "enunciado": MEME + p("<em>Dom Casmurro</em> é narrado em primeira pessoa por seu protagonista, Bento Santiago. No meme, apresenta-se uma característica central desse personagem na passagem “cria várias paranoias sobre coisas”.",
                    "Assinale a alternativa em que a passagem da obra evidencia o traço de personalidade explorado no meme."),
     "imagens": MEME_IMG,
     "explicacao": "<p>Bento diz que sua imaginação era uma “égua ibera”: qualquer brisa a fazia conceber um potro, que logo virava “cavalo de Alexandre”. Ou seja, de quase nada ele cria grandes suspeitas, o mesmo traço “paranoico” do meme. Alternativa <strong>E</strong>.</p><p>O trecho do apelido mostra o jeito recluso e calado de Bento (A). O de “atar as duas pontas da vida” fala da tentativa de reviver a juventude (B). O da timidez mostra a hesitação dele, não a imaginação desconfiada (C). O dos sonhos fala da imaginação de Capitu, não da dele (D).</p>"},
}
completar(Q, R)
