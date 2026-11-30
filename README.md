# Matraqueado — código-fonte

Este branch (`fonte`) guarda o código-fonte e as artes do jogo. O jogo publicado fica no branch `main` (GitHub Pages).

## Estrutura
- `x1/` — scripts de build. `build.sh` aplica, em ordem, os `patch_*.py` sobre a base e gera o jogo; depois roda `exporta_assets.py` (separa imagens em `assets/`) e `pwa.py` (manifest, ícones e service worker).
- `x1/*_arte.json|js` — artes já processadas (base64) usadas pelos patches.
- `bozo/` — arquivos base/intermediários usados pela cadeia (`Matraqueado-antes-x1.html` etc.).
- `arte/` — artes originais e recortes (personagens, patas, ícones do Balcão, abertura, logos). `arte/abertura/cutscene.html` é a abertura.

## Como gerar
Os scripts usam caminhos absolutos `/home/claude/{x1,bozo,arte,site}`:
1. Copie `x1`, `bozo` e `arte` para `/home/claude/`.
2. `bash /home/claude/x1/build.sh`
3. Resultado em `/home/claude/site/` (index.html, assets/, sw.js, cutscene.html), que vai para o branch `main`.

Requisitos: Python 3 com Pillow, numpy e scipy.
