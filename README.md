# Matraqueado — código-fonte (organizado)

O jogo é montado a partir de `src/` num único `index.html` (funciona offline como PWA).

## Pastas
- `src/index.html` — o HTML das telas. As marcas `@@inclui:caminho@@` são trocadas pelo conteúdo dos arquivos na montagem.
- `src/css/` — estilos, separados por assunto e na ordem em que valem (00, 01, 02…).
- `src/js/jogo/` — o código principal do jogo, por assunto. Todas as partes rodam juntas, no mesmo escopo, na ordem dos números:
  - `00-base` · `01-regras` (pontuação) · `02-acoes` (rolar, guardar, anotar) · `03-animacao` · `04-pixel-art` · `05-som` · `06-efeitos` · `07-faixa` · `08-mesa-e-cartela`
  - `10-noitada` · `11-maldicoes` · `12-bonus-e-itens` · `13-caca-niquel` · `14-duelo` · `15-evento-666` · `16-noitada-hud-e-pc` · `17-save-e-continuar`
  - `20-balcao` · `21-mesa-de-treino` · `22-personagens` · `23-menu-inicial` · `24-painel` · `25-tutorial` · `26-tutorial-noitada` · `27-musica-e-ambiente` · `28-modo-teste`
  - `91-duelo/` — a tela do duelo (módulo isolado com shadow DOM): `00-base` · `01-estado` · `02-som` · `03-interface` · `03-tela-html-e-css` · `04-cena` · `05-adversarios` · `06-poderes` · `07-garrafa` · `08-turno-jogador` · `09-turno-adversario` · `10-quem-comeca` · `11-itens` · `12-abertura-do-chefe` · `13-eventos` · `14-inicializacao`
  - `90-inicializacao` · `92-inicializacao-final` — o que roda ao abrir o jogo, na ordem original (cada linha marcada com o assunto, ex.: `/*[noitada]*/`). Funções e dados podem ficar em qualquer arquivo; só o que *executa* ao carregar precisa ficar aqui, na ordem.
- `src/js/*.js` — scripts independentes: perfis e password, gesto de voltar, pré-carregamento de imagens, núcleo do duelo X1.
- `src/sw.template.js` — service worker (offline).
- `publico/` — imagens (`assets/`), ícones, manifesto e a abertura (`cutscene.html`).

## Montar
    python3 montar.py [pasta_de_saida]
Saída padrão: `/home/claude/site`. A versão das imagens (`?hash`) e do service worker é calculada sozinha.

## Histórico
As pastas `x1/`, `bozo/` e `arte/` guardam a cadeia antiga de remendos e as artes originais. O jogo hoje é montado só por `mq/`.
