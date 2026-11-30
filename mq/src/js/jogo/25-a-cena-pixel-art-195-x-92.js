/* ---------- a cena (pixel art, 195 x 92) ---------- */
var CENA={ang:Math.PI,alvo:Math.PI,vel:0,t:0,pisca:0,proxPisca:2,boom:null,morto:null,dadosDele:null,olha:0,fag:[]};
var cv=$("cena"),g=cv.getContext("2d");g.setTransform(2,0,0,2,0,0);   // cena em 2x: coordenadas continuam 195x92

