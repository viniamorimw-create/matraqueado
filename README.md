# Matraqueado — código-fonte (organizado)

O jogo é montado a partir de `src/` num único `index.html` (funciona offline como PWA).

## Pastas
- `src/index.html` — o HTML das telas. As marcas `@@inclui:caminho@@` são trocadas pelo conteúdo dos arquivos na montagem.
- `src/css/` — estilos, separados por assunto e na ordem em que valem (00, 01, 02…).
- `src/js/jogo/` — o código principal do jogo, em partes por assunto (regras, noitada, duelo, tutorial, som…). Todas as partes rodam juntas, no mesmo escopo, na ordem dos números.
- `src/js/*.js` — scripts independentes: perfis e password, gesto de voltar, pré-carregamento de imagens, núcleo do duelo X1.
- `src/sw.template.js` — service worker (offline).
- `publico/` — imagens (`assets/`), ícones, manifesto e a abertura (`cutscene.html`).

## Montar
    python3 montar.py [pasta_de_saida]
Saída padrão: `/home/claude/site`. A versão das imagens (`?hash`) e do service worker é calculada sozinha.

## Histórico
As pastas `x1/`, `bozo/` e `arte/` guardam a cadeia antiga de remendos e as artes originais. O jogo hoje é montado só por `mq/`.
