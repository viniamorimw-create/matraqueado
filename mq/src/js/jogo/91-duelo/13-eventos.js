
// abrir(cfg): cfg = {tag (texto ao lado da placa), rodadas, limites, look, nome, pensa, forca, pontosEu(id,dados,boca), aoFim(res), aoSair()}; sem cfg = duelo avulso padrão
function abrir(cfg){
  cfg=cfg||{};CFG={look:cfg.look||0,nome:cfg.nome||"Rival",curto:cfg.curto||"",pensa:cfg.pensa==null?1:cfg.pensa,forca:cfg.forca||0,erro:cfg.erro||0,podTxt:cfg.podTxt||"",pontosEu:cfg.pontosEu||null,aoFim:cfg.aoFim||null,aoSair:cfg.aoSair||null,ext:cfg.ext||null};
  RODADAS=cfg.rodadas||8;LIMITES=cfg.limites||[60,55,50,45,40,35,30,25];
  $("tag-fase").textContent=cfg.tag||"X1";
  host.hidden=false;X1.prepara();tema();novo();if(!rodando){rodando=true;CENA.ult=0;requestAnimationFrame(desenhaCena)}}
function fechar(){ficha++;rodando=false;host.hidden=true}
