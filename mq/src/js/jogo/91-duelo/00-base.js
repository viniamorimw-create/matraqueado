
/* ---------- MODO X1 (duelo) ----------
   Vive numa tela própria, isolada do resto do jogo (shadow DOM): o visual e os nomes daqui não se misturam com os do jogo.
   Regras: cada um com a sua cartela; um joga, dá o tapa e a garrafa aponta para o outro. Depois que os dois jogam, a garrafa confere
   a diferença de pontos: passou do limite (LIMITES: começa em 60 e cai 5 por rodada), estoura em quem está atrás. 8 rodadas.
   O cérebro do adversário e a pontuação estão no objeto X1 (script anterior). Ainda sem relíquias, maldições ou itens. */
var X1UI=(function(audioDoJogo,efeitosOk){

function $(id){return raiz.getElementById(id)}
// CFG: o duelo da vez. No Modo Noitada cada fase de duelo passa o seu (rodadas, limites, adversário, força, relíquias do jogador)
var CFG={look:0,nome:"Rival",pensa:1,forca:0,pontosEu:null,aoFim:null,aoSair:null,ext:null};
function E(){return CFG.ext||{}}
function maxL(){return (E().lances||3)+(J.extra||0)}          // lances do jogador na rodada (quarto lance, itens e rolamento extra somam)
function nomeR(){return CFG.nome}
var ORDEM=[0,6,3, 1,7,4, 2,8,5, 9];                              // posição das casas na grade (igual à cartela do jogo)
var J,vendo="eu",ocupado=false;
