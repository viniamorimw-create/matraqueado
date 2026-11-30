# CSS comum (jogo e duelo): dados desenhados pela folha de faces (6 cores x 6 valores) em var(--dados)
CSS = """
/* ---------- dados em pixel art (folha de faces: linhas = cor, colunas = valor) ---------- */
.dado[data-v]{background:var(--dados) 0 0/600% 600% no-repeat border-box!important;border-color:transparent!important;box-shadow:none!important;image-rendering:auto;filter:drop-shadow(0 3px 0 rgba(0,0,0,.45))}
.dado[data-v] i{visibility:hidden}
.dado[data-v="2"]{background-position-x:20%!important}.dado[data-v="3"]{background-position-x:40%!important}.dado[data-v="4"]{background-position-x:60%!important}.dado[data-v="5"]{background-position-x:80%!important}.dado[data-v="6"]{background-position-x:100%!important}
.dado.carta-alto[data-v]{background-position-y:40%!important}.dado.carta-par[data-v]{background-position-y:80%!important}.dado.carta-ouro[data-v]{background-position-y:100%!important}
.dado.v666[data-v]{background-position-y:20%!important}
.dado.m-verm[data-v]{background-position-y:20%!important}.dado.m-azul[data-v]{background-position-y:40%!important}.dado.m-gem[data-v]{background-position-y:60%!important}
.dado.guardado[data-v]{filter:drop-shadow(0 0 2px #ff252d) drop-shadow(0 0 6px rgba(255,37,45,.9))}
.rolar::after{width:28px;height:26px;image-rendering:auto}
.copo-btn canvas,#copo{image-rendering:auto}
.rolar:active::after{background-image:var(--pata2,var(--pata))}
"""
