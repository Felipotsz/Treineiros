# Arquivos da raiz do domínio

O AdSense e os buscadores só leem `ads.txt` e `robots.txt` na **raiz do domínio**
(`https://felipotsz.github.io/ads.txt`), nunca dentro da pasta do projeto
(`https://felipotsz.github.io/Treineiros/ads.txt` é ignorado).

Enquanto o site estiver em `felipotsz.github.io/Treineiros/`, a raiz é outro repositório:

1. No GitHub, crie um repositório público chamado exatamente `felipotsz.github.io`.
2. Copie para ele os arquivos desta pasta: `index.html`, `404.html` (leva quem digitar `/treineiros/` em minúsculas, o endereço antigo, para `/Treineiros/`), `treineiros/sw.js` (desliga o modo offline antigo, ver abaixo), `robots.txt` e, depois de ter o ID do AdSense, `ads.txt`.
3. Em `ads.txt`, troque `pub-0000000000000000` pelo seu ID de editor do AdSense (sem o "ca-").
4. Settings > Pages > Branch `main` / pasta raiz. Em alguns minutos, `https://felipotsz.github.io/ads.txt` abre.

Se o projeto passar para um domínio próprio (ex.: `treineiros.com.br`), esses três arquivos vão para a raiz
do próprio repositório Treineiros (o `index.html` daqui não, porque lá já existe o do site) e este repositório
extra deixa de ser necessário. Ver CONTEXTO.md, seção "Lançamento".

## `treineiros/sw.js`: o modo offline do endereço antigo

Até 28/12/2026 o site ficava em `/treineiros/` (minúsculo). Quem o abriu nessa época tem um service worker
registrado nesse endereço. O navegador procura atualizações dele em `/treineiros/sw.js`, que agora é servido
por este repositório. A versão daqui não guarda nada: apaga as cópias do endereço antigo, desliga a si mesma
e leva as abas abertas para `/Treineiros/`. O progresso (localStorage) não se perde, porque é do domínio.
Pode ser apagado daqui a alguns meses, quando ninguém mais tiver a versão antiga.
