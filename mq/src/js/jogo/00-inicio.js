
(function(){
"use strict";
var CATS=[
  {id:"u1",nome:"Ás",desc:"soma dos 1",n:1},
  {id:"u2",nome:"Duque",desc:"soma dos 2",n:2},
  {id:"u3",nome:"Terno",desc:"soma dos 3",n:3},
  {id:"u4",nome:"Quadra",desc:"soma dos 4",n:4},
  {id:"u5",nome:"Quina",desc:"soma dos 5",n:5},
  {id:"u6",nome:"Sena",desc:"soma dos 6",n:6},
  {id:"full",nome:"Full",desc:"3 + 2 iguais · 15 (20 de boca)"},
  {id:"seq",nome:"Seguida",desc:"1–5 ou 2–6 · 20 (25 de boca)"},
  {id:"quadra",nome:"Quadrada",desc:"4 iguais · 25 (30 de boca)"},
  {id:"general",nome:"General",desc:"5 iguais · 50 (100 de boca)"}
];
var ORDEM=["u1","full","u4","u2","seq","u5","u3","quadra","u6","general"];
var vendo=0,ultCasa=null;   // ultCasa: casa recém-anotada (ganha o carimbo)
var PINGOS={1:[4],2:[0,8],3:[0,4,8],4:[0,2,6,8],5:[0,2,4,6,8],6:[0,2,3,5,6,8]};
var MAX_JOGADAS=3;
var S, rolando=false;
var $=function(id){return document.getElementById(id)};

