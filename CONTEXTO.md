# Treineiros: contexto completo do projeto

Documento para continuar o trabalho numa conversa nova (com uma IA ou com outra pessoa). Leia inteiro antes de mexer em qualquer coisa. Atualizado em 15/12/2026.

---

## 1. O que é

O **Treineiros** é um site gratuito de simulados com **provas oficiais** de três vestibulares:

- **ETEC** (Vestibulinho do Centro Paula Souza, ensino técnico em SP): 16 provas, de 2017 a 2027 (1º semestre de 2027 é a mais nova).
- **FATEC** (Vestibular Fatec, ensino superior tecnológico em SP): 16 provas, de 2017 a 2027 (1º semestre de 2027 é a mais nova).
- **Enem** (Inep): 100 provas, de 1998 a 2026, separadas por área a partir de 2009.

Ao todo, **134 provas e 6.484 questões**. Cada questão tem o gabarito oficial e uma explicação comentada (por que a certa está certa e por que cada errada está errada). 6.045 explicações foram revisadas por professores e voluntários e mostram o selo "Questão revisada". As 439 restantes (as 225 do Enem 2026, as 50 da ETEC 2027/1, as 60 da FATEC 2027/1, as 50 da ETEC 2025/2 e as 54 da FATEC 2025/1) foram escritas com ajuda de IA e mostram "Explicação ainda não revisada".

**Propósito** (texto da página Sobre): que estudar com as provas de verdade não dependa de quanto alguém pode pagar. Gratuito e sem limite, tudo num lugar só, correção na hora, feito para se concentrar, para todo mundo (celular, sem internet, acessível).

**Criador**: Felipe Gustavo Bieco, desenvolvedor web do estado de São Paulo. Contato público do projeto: educacao.treineiros@gmail.com. LinkedIn: https://www.linkedin.com/in/felipe-bieco-879893324/ · GitHub: https://github.com/Felipotsz. O telefone, o e-mail pessoal e o endereço do currículo **não** vão para o site.

**Repositório**: https://github.com/Felipotsz/Treineiros (público; renomeado para minúsculo em 15/12/2026 e de volta para `Treineiros`, com T maiúsculo, em 28/12/2026). Endereço: GitHub Pages, `https://felipotsz.github.io/Treineiros/`, configurado no og:url do `index.html`, de onde `tools/gerar_paginas.py` tira o endereço do `sitemap.xml`, do `robots.txt`, das páginas `q/` e dos links canônicos das páginas fixas. Para mudar de endereço (domínio próprio), troque o og:url e o og:image do `index.html` e rode `python3 tools/validar.py --aceitar-assuntos --indexar`.

**Próximo passo de negócio**: o site vai ao ar em breve e vai usar **anúncios do Google (AdSense)**. Por isso, as frases "sem anúncios" e "sem fins lucrativos" foram tiradas do site em 15/12/2026. Ver a seção 10.1.

---

## 2. Como o dono do projeto gosta de trabalhar

- Escreve em português do Brasil. Respostas em português.
- Quer um **conselheiro, não um assistente**: começar pela verdade incômoda; nada de elogio de enchimento ("Ótima pergunta", "Faz sentido"); marcar a confiança das afirmações principais com [Certo], [Provável] ou [Chute]; ao discordar, usar "Discordo porque… O que eu faria no lugar… O risco do seu caminho é…"; manter a posição se ele insistir sem fato novo.
- Para mudanças visuais, o fluxo combinado é: gerar **2 ou 3 versões** de uma página num quadro de design (o canvas "Treineiros: páginas internas", um artifact do tipo Design no claude.ai: https://claude.ai/artifact/X21oLb31bgKyz86g2ttMid), ele escolhe ou pede uma **mesclagem** ("a abertura da A, a seção X da B"), e só então a versão escolhida entra no site. O quadro guarda só as versões escolhidas.
- Preza **responsividade** (celular primeiro) e **acessibilidade**.
- Recebe o site como **zip** (ou pelo repositório), com um resumo curto do que mudou e do que ele precisa conferir.
- Quer honestidade sobre o que não foi revisado por pessoas.

---

## 3. Tecnologia e regras de código

- **HTML, CSS e JavaScript puro**, site estático, sem build, sem framework, sem backend, sem login. Funciona abrindo com qualquer servidor estático (`python3 -m http.server`).
- Caminhos **relativos** (GitHub Pages em subpasta).
- **Cores só em `css/variables.css`** (tokens), com tema claro e noturno (`html[data-theme="dark"]`). Tamanhos em `rem`.
- Código e comentários em português.
- Lógica pura separada do DOM: `js/motor.js` (cronômetro, pontuação, estado do simulado, TRI) e `js/registro.js` (erros, revisão espaçada, estatísticas).
- Dados do aluno **só no navegador**, via `js/storage.js` (objeto `Armazem`, com prefixo `treineiros:` no localStorage, e cai para sessionStorage e memória se o localStorage falhar). Nada é enviado a servidor.
- Futuro: converter para **React** quando o site tiver domínio e houver motivo (a ideia de um "Treineiros+" pago só faz sentido com React e backend). A divisão já facilita: `motor.js` e `registro.js` viram hooks/serviços.

### Identidade visual

- Fontes (guardadas no próprio site, `assets/fonts/`, licença SIL OFL): **Playfair Display** (títulos), **Source Serif 4** (texto e interface), **Cedarville Cursive** (assinatura "Felipe"). O menu de acessibilidade carrega sob demanda **Atkinson Hyperlegible** e **OpenDyslexic**.
- Paleta principal: fundo `#E0E1E3`, folha `#F7F8F8`, texto `#06191F`, tinta (azul-petróleo escuro) `#05333A`, caneta `#09565D`, ouro `#735826` / `#C9A86A`, destaque claro `#8CC3BF`. Estética de "folha de prova": bolhas de cartão-resposta, linhas pautadas, carimbos.
- Logo: `assets/logo-dia.png` e `logo-noite.png` (cabeçalho e rodapé, via `MARCA` em `js/layout.js`); favicons em `favicon.ico`, `favicon-32.png`, `favicon-192.png`.

---

## 4. Páginas

| Página | O que faz |
|---|---|
| `index.html` | Início: abertura com números, abas dos cadernos (Enem, ETEC, FATEC), como funciona, apoio (Pix), próximas provas. Título: "Treineiros \| Simulados e Provas". |
| `provas.html` | Todas as edições por ano, filtro por banca e ano, situação de cada prova neste aparelho, "guardar para usar sem internet". No Enem, uma linha por ano com uma pílula por área; Linguagens é uma pílula só (a língua se escolhe na abertura). |
| `simulado.html` | O simulado: abertura (capa do caderno, escolha de cronômetro, modo estudo ou modo prova, na tela ou cartão-resposta; no Enem Linguagens, a língua: Inglês, Espanhol ou as duas), prova com mapa, marcar para revisão, chute, eliminar alternativas, atalhos, ocultar tempo, modo foco, ampliar figura, rascunho, anotações, pausa, andamento salvo. |
| `resultado.html` | Folha corrigida, acertos por matéria, tempo por questão, revisão com anotações, refazer só as erradas, pontuação no formato da banca (ETEC com pontuação acrescida; Enem com estimativa TRI quando a prova tem os parâmetros), compartilhar e imprimir. |
| `questao.html` | Questão avulsa para mandar a alguém (`?id=<prova>&n=<número>`). Existem também páginas estáticas de cada questão em `q/<prova>/<n>.html`, para o Google. |
| `busca.html` | Treinar por assunto: mapa de assuntos por matéria, busca por palavra (índices em `data/busca/`, carregados aos poucos), montar uma lista e treinar. |
| `lista.html` | Lista compartilhada (`?l=prova:1.2~prova2:5&t=nome`). |
| `estudo.html` | Meu estudo: hoje (meta diária, sequência, contagem regressiva), minha rotina (dias, horários, matérias, lembretes no calendário em .ics ou Google), revisão espaçada (1, 3, 7, 14 e 30 dias), simulado misto (ETEC, FATEC, Enem por área ou mescla; mesclado não tem nota), treino por matéria, estatísticas, caderno de erros. |
| `redacao.html` | Redação: temas oficiais (Enem e FATEC), temas extras com sorteio ou livre, cronômetro, folha pautada com contagem de linhas, autoavaliação nas 5 competências do Enem. Temas em `data/redacao.json`. |
| `vestibulares.html`, `etec.html`, `fatec.html`, `enem.html` | Páginas informativas sobre cada vestibular (inclui a calculadora de nota da FATEC em `js/notafatec.js`). |
| `funcionalidades.html` | Tudo o que dá para fazer no site. |
| `sobre.html` | Sobre: ficha do projeto (foto em moldura dourada, criador, localização "Estado de São Paulo", profissão, provas, acervo, custo, LinkedIn, GitHub, e-mail), o propósito (frase + 5 pontos), a origem como "Questão 01" interativa (`js/sobre.js`), as regras do projeto, linha do tempo "De estudante a quem faz", outros projetos (Lions Clube de Tatuí, Grupo Planeta Ferramentas, Lunna Presentes), "Pronto para treinar?". No menu de cima (computador) e na folha "Mais" (celular). |
| `apoie.html` | Apoio: Pix (QR em `assets/apoio/pix-qr.png`, chave educacao.treineiros@gmail.com, nome Felipe Gustavo Bieco) e formas de ajudar sem gastar. |
| `fontes.html` | Fontes, créditos, tipografia, resumo da privacidade e o painel público da revisão (`js/transparencia.js`). |
| `privacidade.html` | Política de privacidade (LGPD, cookies, AdSense, menores). Atualize a data no topo a cada mudança. |
| `importar.html` | Receber o progresso vindo de outro aparelho (link ou QR, `js/transferir.js`; os dados vão no `#` do endereço). |
| `revisar.html` | Página do autor para revisar explicações (fora do menu e do Google). Gera `revisao.json`, aplicado com `tools/aplicar_revisao.py`. |
| `404.html` | Página não encontrada. |

**Navegação**: no computador, menu de cima com Provas, Treinar por assunto, Redação, Vestibulares e Sobre, mais "Meu estudo", o botão de acessibilidade e o modo noturno. No celular, barra fixa embaixo com 5 destinos (Início, Provas, Meu estudo, Redação, Mais) e a folha "Mais" com o resto. Tudo isso é injetado por `js/layout.js`, que também põe a faixa de apoio com a foto e o nome do criador no fim das páginas (exceto início, Apoie, Sobre e simulado).

---

## 5. JavaScript (pasta `js/`)

- `layout.js`: cabeçalho, rodapé, faixa de apoio, barra do celular, região `aria-live` (`window.anunciar`) e registro do service worker.
- `theme.js`: tema claro/noturno e as escolhas de acessibilidade, aplicados no `<head>` para não piscar.
- `acessibilidade.js` + `css/acessibilidade.css`: menu de acessibilidade (Alt + A): tamanho do texto (85% a 150%), fonte legível e para dislexia, espaçamento, alto contraste, daltonismo, destacar links, régua e máscara de leitura, leitura em voz alta, VLibras (só carrega ao ligar), reduzir animações, foco reforçado, cursor grande.
- `config.js`: configurações editáveis (e-mail de contato, fontes oficiais, GoatCounter, Pix, próximas provas, pontuação de cada banca, intervalos da revisão, TRI).
- `dados.js`: carrega `data/provas.json`, `data/edicoes.json`, índices e provas, com cache.
- `motor.js`, `registro.js`, `treino.js` (prova virtual com questões de várias provas), `linguas.js` (Enem Linguagens com escolha de língua; "as duas" é montada na hora, 50 questões, tempo proporcional, sem cartão-resposta e sem TRI).
- `simulado.js`, `resultado.js`, `questao.js`, `provas.js`, `busca.js`, `lista.js`, `estudo.js`, `rotina.js`, `redacao.js`, `home.js`, `vestibulares.js`, `sobre.js`, `apoie.js`, `transparencia.js`, `revisar.js`, `reportar.js` (relato de erro por e-mail), `backup.js` (exportar/importar progresso), `transferir.js`, `formulas.js` (KaTeX, guardado em `assets/vendor/`, só quando a página tem fórmula), `render.js` (HTML de questão), `logo.js`, `indice-pag.js`, `notafatec.js`, `storage.js`.

Chaves guardadas no navegador (prefixo `treineiros:`): `andamento:<id>`, `resultado:<id>`, `rascunho:<id>`, `historico`, `erros`, `notas`, `atividade`, `meta`, `alvo`, `prefs` (inclui `lingua`), `perfil`, `perfil-etapa`, `rotina`, `treino-ativo`, `redacoes`, `redacao-atual`, `tema`, `acessibilidade` etc.

---

## 6. Dados (pasta `data/`)

- `data/provas/<id>.json`: uma prova. Campos da prova: `id`, `banca` (Enem, ETEC ou FATEC), `ano`, `semestre` (ETEC/FATEC), `titulo`, `fonte`, `dataExame`, `duracaoMinutos`, opcionais `tema`, `apresentacao`, `imagensProva`, `area`, `caderno`, `dia` (Enem), `linkProva`, `fonteGabarito`. Cada questão: `numero`, `materia`, `assunto`, `tags`, `area` (Enem), `origem.numeroOriginal`, `enunciado` (HTML), `imagens` (`src`, `alt`, `legenda`), `alternativas` (A a E), `gabarito` (letra ou "ANULADA"), `anulacao` (`fonte`: oficial/analise, `motivo`), `retificada`, `explicacao` (HTML), `explicacaoRevisada`, `tri` (parâmetros, quando houver).
- `data/provas.json`: índice gerado (`validar.py --indexar`), com contagens, matérias, assuntos, revisadas, anuladas.
- `data/edicoes.json`: todas as edições, inclusive as sem prova (`status`: "sem-prova", pandemia; "em-breve").
- `data/assuntos.json`: assuntos oficiais por matéria (reaproveitar nomes).
- `data/indice-questoes.json` e `data/busca/<matéria>-t.json` / `-p.json`: índices leves e de busca (gerados).
- `data/redacao.json`: temas de redação. `data/revisores.json`: créditos (vazio; os revisores não são identificados no site).

Decisões de conteúdo já tomadas:
- Português, Língua Portuguesa e Literatura foram unificados em **Português** (Literatura virou assunto).
- O selo "Questão revisada" não mostra nomes.
- FATEC 2025, 2º semestre, tem **64** questões (não 60).
- Enem 2026: 1º dia pelo caderno azul, 2º dia pelo amarelo (a página do Enem avisa). Matemática Q153 do amarelo (159 do azul) anulada pelo Inep; explicação mostra a conta esperada e a inconsistência (150 gols marcados × 165 sofridos).
- Letras de música e poemas protegidos ficam como **imagem com descrição**, nunca transcritos.
- Datas das próximas provas ficam como "Data em breve" até o edital sair (`proximasProvas` em `js/config.js`).

---

## 7. Ferramentas (pasta `tools/`)

- `validar.py`: valida todas as provas; `--indexar` gera `data/provas.json`, índices, `q/`, `sitemap.xml` e a lista do `sw.js`; `--aceitar-assuntos` inclui assuntos novos em `data/assuntos.json`.
- `gerar_paginas.py` (páginas estáticas e sitemap; chamado pelo `--indexar`), `gerar_sw.py` (service worker), `gerar_logo.py`.
- `testar_navegador.js`: testes de ponta a ponta com Playwright (fluxos do simulado, resultado, busca, estudo, acessibilidade, escolha de língua, rolagem lateral e figuras de todas as questões). `SO=<id>` limita a passagem por questões a uma prova. Precisa terminar com "Tudo certo.".
- `auditar.js` (auditoria de páginas), `aplicar_revisao.py` (aplica a revisão do autor), `importar_microdados.py` (parâmetros TRI do Enem).
- `tools/extracao/` e `tools/extracao/trabalho/`: extração das provas. **Como adicionar uma prova está em `ADICIONAR-PROVAS.md`.** O diário de cada prova e as lições aprendidas estão em `tools/extracao/trabalho/PROGRESSO.md`.
- `.github/workflows/validar.yml`: a cada push, valida as provas e roda os testes de navegador e a auditoria.

**Cuidado importante**: depois que uma prova foi revisada (em `revisar.html` + `aplicar_revisao.py`), as correções estão **só no `data/provas/<id>.json`**, não no `ajustes.py`. Rodar o `montar.py` de novo numa prova antiga apaga as revisões e volta `explicacaoRevisada` para false. Só remonte uma prova antiga se for para corrigir algo que exige isso, e reaplique as revisões depois.

---

## 8. Recursos fora do repositório

- PDFs oficiais: baixar dos sites das bancas (links em `js/config.js`, `fontesOficiais`). Não ficam no site nem no repositório.
- Quadro de design (canvas no claude.ai): https://claude.ai/artifact/X21oLb31bgKyz86g2ttMid. Tem as versões escolhidas de cada página (campos, provas, resultado, Meu estudo, treinar por assunto, redação, vestibulares, Apoie, funcionalidades, abertura do simulado, questão avulsa, lista, início da redação, receber progresso, rotina, simulado misto, Sobre).
- Contagem de visitas: GoatCounter, código "treineiros" em `js/config.js` (sem cookies).

---

## 9. Histórico recente (o que foi feito, em ordem)

1. Versões A escolhidas para: abertura do simulado, questão avulsa, lista compartilhada, início da redação, receber progresso.
2. Selo "Questão revisada" nas 6.045 questões; Português unificado; busca dividida por matéria; "Data em breve".
3. Minha rotina (Meu estudo, capítulo 2) com lembretes no calendário.
4. Logo novo, favicons, QR do Pix.
5. Simulado misto (ETEC, FATEC, Enem por área, mescla).
6. Enem 2026 completo (225 questões, explicações ainda não revisadas).
7. Menu de acessibilidade.
8. Página Sobre (versão mesclada do quadro), nome do criador sob a foto nas chamadas de apoio, foto nova.
9. Escolha da língua estrangeira no Enem (Inglês, Espanhol ou as duas).
10. 15/12/2026: ETEC 2027, 1º semestre (prova de 06/12/2026, tema "Casa e moradia", 50 questões, 21 figuras, explicações ainda não revisadas); frases "sem anúncios" removidas; guia `ADICIONAR-PROVAS.md`; este documento; caminhos das ferramentas de extração passaram a ser relativos ao repositório (antes apontavam para `/home/claude/extracao`).
11. 15/12/2026, acabamento visual: espaço entre os botões do fim da folha "Mais" (celular), entre a lista de temas extras e "Sortear um tema" (redação), calculadora da FATEC refeita em grade (rótulo em cima, 1 coluna no celular, 2 no PC), links do rodapé sem sublinhado (sublinha no hover/foco), segmentos que não quebram linha no celular, apresentação da prova no simulado com respiro interno, cabeçalho da prova e correção comentada na largura da coluna da questão no PC, "Outras formas de ajudar" em 2×2. Correções de conteúdo: a FATEC teve 64 questões no 2º semestre de 2025 e 60 desde 2026 (texto e calculadora diziam "60 desde 2025"). `tools/gerar_sw.py` passou a ignorar arquivos e pastas que começam com ponto: o `sw.js` estava listando `.gitignore` (e, com commits locais, arquivos de `.git/`), o que pode quebrar a instalação offline.
12. 15/12/2026, preparação para o lançamento: `privacidade.html`; anúncios do AdSense prontos para ligar por `Config.anuncios` (não personalizados, um bloco só, fora da prova); "sem fins lucrativos" trocado por "mantido pelos anúncios e pelo apoio de quem usa"; `tools/raiz-do-dominio/`; filtros da `revisar.html` em grade; `lista.html` vazia ganhou botões no lugar da faixa vazia.
13. 15/12/2026: repositório renomeado para `treineiros`; `assets/og.png` refeito com o logo atual (fonte em `tools/og/`, refazer com `node tools/og/gerar.js`); links canônicos nas páginas fixas (gerados pelo `--indexar`); `404.html` funciona em qualquer profundidade de endereço; no resultado do Enem Linguagens, botão "Fazer as 5 de Espanhol/Inglês" (abre uma lista com as 5 questões da outra língua).
14. 15/12/2026: **ETEC 2025/2** (50 questões, 06/07/2025) e **FATEC 2025/1** (54 questões, 12/01/2025), as duas aplicadas pela banca IDECAN e ausentes da página de provas anteriores do Centro Paula Souza (os PDFs estão no armazenamento do próprio CPS). Formato diferente (questões numeradas "1.", linhas divisórias, coluna de rascunho): `rascunho.py` ganhou as opções `NUM_PONTO=1` e `SEM_FIGURAS=1`, e `trabalho/tools/idecan.py` limpa o rascunho dessas provas. Textos sobre o número de questões da FATEC corrigidos (54 até o 1º semestre de 2025).
15. 16/12/2026: publicação. Envio pelo GitHub (página de upload, pasta por pasta), repositório renomeado, raiz do domínio criada, CI consertado (`ubuntu-24.04`, porque o Playwright 1.56 não roda no `ubuntu-latest` 26.04; Playwright e axe-core instalados no mesmo `npm install --no-save`, senão o segundo apaga o primeiro). A auditoria achou o aviso da `enem.html` com texto claro sobre fundo claro (invisível) e dois contrastes fracos, corrigidos.
16. 28/12/2026: **FATEC 2027/1** (prova de 13/12/2026, tema implícito "livros e literatura", 60 questões, 15 figuras, gabarito retificado com Q10 e Q15 trocadas para B, explicações ainda não revisadas). Poemas com direitos (Gullar, Szymborska, Langston Hughes) como imagem; Castro Alves transcrito (domínio público). Com ela, nenhuma edição fica "em breve"; o teste 17 do navegador passou a conferir que a FATEC 2027/1 aparece disponível.
17. 28/12/2026: repositório renomeado de `treineiros` para `Treineiros` (pedido do dono). Endereço novo `https://felipotsz.github.io/Treineiros/`; links canônicos, sitemap, robots, og e as 6.484 páginas `q/` regenerados. Na raiz do domínio, o `404.html` passou a levar o endereço minúsculo para o maiúsculo, e `treineiros/sw.js` apaga as cópias offline do endereço antigo e manda as abas para o novo.
---

## 10. Pendências e próximos passos conhecidos

- **Lançamento e anúncios**: ver a seção 10.1, abaixo. O código está pronto; faltam os passos do dono (domínio, conta do AdSense, painel).
- Revisar por pessoas as 439 explicações novas (Enem 2026, ETEC 2027/1, FATEC 2027/1, ETEC 2025/2 e FATEC 2025/1). Das que eu escrevi, as que mais merecem atenção: Enem 2026 Matemática Q168 (projeção dos blocos) e Q171 (usa π ≈ 3,14 sem o enunciado dar).

### 10.1 Lançamento (passo a passo do dono)

O que já está no código (15/12/2026):
- `privacidade.html`: política de privacidade completa (armazenamento local, GoatCounter, AdSense e cookies, menores e ECA Digital, outros serviços, direitos LGPD). Link no rodapé e na folha "Mais"; `fontes.html` tem um resumo que aponta para ela.
- Anúncios: `Config.anuncios` em `js/config.js` (`cliente` e `blocoRodape`), código em `js/layout.js`, estilo `.publi` em `css/components.css`. Com `cliente` preenchido, o script do Google carrega só nas páginas permitidas (início, provas, busca, vestibulares, ETEC, FATEC, Enem, funcionalidades, sobre, fontes, privacidade, resultado, questão avulsa e páginas `q/`). Com `blocoRodape` também, aparece **um** bloco rotulado "Publicidade" no fim do conteúdo, antes da faixa de apoio. Nunca no simulado, redação, Meu estudo, Apoie, lista, importar e revisar. Sempre pede anúncios **não personalizados** (`requestNonPersonalizedAds = 1`).
- `tools/raiz-do-dominio/`: `ads.txt`, `robots.txt` e um `index.html` de redirecionamento para a raiz do domínio, com instruções.

O que o dono precisa decidir e fazer:
1. **Endereço** (FEITO em 16/12/2026, mudado em 28/12/2026): o repositório chama `Treineiros` e o site fica em `/Treineiros/` (o GitHub Pages diferencia maiúsculas). O repositório `Felipotsz/felipotsz.github.io` tem `index.html`, `404.html` (leva `/treineiros/...`, o endereço antigo, para `/Treineiros/...`), `treineiros/sw.js` (desliga o modo offline do endereço antigo) e `robots.txt`. Falta só o `ads.txt`, quando houver o ID do AdSense. As opções eram:
   - **Domínio próprio (recomendado)**, ex.: `treineiros.com.br` (registro.br, cerca de R$ 40 por ano). Resolve maiúscula, `ads.txt` e `robots.txt` de uma vez. Passos: registrar; criar o arquivo `CNAME` na raiz do repositório com o domínio; apontar o DNS para o GitHub Pages; trocar o og:url do `index.html` e os endereços em `robots.txt`; rodar `python3 tools/validar.py --aceitar-assuntos --indexar`; copiar `tools/raiz-do-dominio/ads.txt` para a raiz do repositório.
   - **Ficar no github.io** (escolhido): o nome do repositório precisa bater com o og:url do `index.html`, maiúsculas incluídas, e criar o repositório `felipotsz.github.io` com os arquivos de `tools/raiz-do-dominio/` (ver o LEIA.md de lá). O AdSense aceita subdomínios de `github.io` porque esse domínio está na Public Suffix List.
2. **Publicar** (FEITO em 16/12/2026): no ar em https://felipotsz.github.io/Treineiros/ (GitHub Pages, branch `main`, raiz). Conferido no navegador: páginas, dados, amostra do sitemap, os 117 arquivos do `sw.js`, service worker ativo, simulado até o resultado, sem erros no console.
3. **Google Search Console**: adicionar o site e enviar o `sitemap.xml`.
4. **AdSense**: criar a conta (com o e-mail do projeto), adicionar o site, pôr o ID em `Config.anuncios.cliente`, publicar e pedir a revisão. Pôr o ID também no `ads.txt` da raiz do domínio.
5. **No painel do AdSense, antes de exibir anúncios**:
   - **desligar os anúncios automáticos** (eles ignorariam as regras de onde pode ter anúncio);
   - Privacidade e mensagens: ativar a mensagem de consentimento do Google para Europa, Reino Unido e Suíça (é a plataforma certificada que o Google exige);
   - Controles de bloqueio > Categorias gerais e sensíveis: bloquear apostas e jogos de azar, bebidas alcoólicas, namoro, conteúdo sexual sugestivo, religião e política, e qualquer outra imprópria para menores. A política de privacidade **promete** esse bloqueio;
   - Anúncios > Por bloco de anúncios: criar um bloco "Display" responsivo e pôr o número (data-ad-slot) em `Config.anuncios.blocoRodape`.
6. Depois de ligar: abrir o site no celular e no PC, claro e escuro, e conferir o bloco (sem rolagem lateral, sem anúncio no simulado).

Por que só anúncios não personalizados: boa parte do público tem menos de 18 anos (o Vestibulinho ETEC é feito no 9º ano). O ECA Digital (Lei 15.211/2025, em vigor desde 17/03/2026) proíbe usar perfil de comportamento de crianças e adolescentes para direcionar publicidade. Anúncio não personalizado rende menos, mas é o que a lei permite sem verificar idade. Não é parecer jurídico: na dúvida, consultar um advogado.

---

## 11. Como entregar mudanças

1. Rodar `python3 tools/validar.py --aceitar-assuntos --indexar` (0 erro).
2. Rodar `node tools/testar_navegador.js http://localhost:8123/` (com `python3 -m http.server 8123` aberto) até "Tudo certo.".
3. Gerar o zip com `tools/extracao/trabalho/tools/salvar.sh <nome>` (sem `.git`, sem PDFs) ou fazer commit e push no repositório.
4. Resumir para o dono: o que mudou, o que ele precisa conferir, o que não foi revisado por pessoas.
