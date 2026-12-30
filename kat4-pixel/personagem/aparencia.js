/* KAT4verso: aparência do personagem (compartilhado entre o criador de personagem do Matraqueado e o Salão)
   A aparência é guardada como um código curto ("gato:0000000000"): espécie + a opção escolhida em cada parte.
   As cores trocam por região do sprite (mapa de regiões do ateliê): cada cor original vira a cor da rampa nova
   com a mesma claridade, então o desenho e o sombreado continuam iguais. Espécies novas entram com folhas próprias. */
(function () {
  var ESPECIES = [
    { id: 'gato', nome: 'Gato', base: 'purim', livre: true },
    { id: 'cachorro', nome: 'Cachorro', livre: false },
    { id: 'onca', nome: 'Onça', livre: false },
    { id: 'guaxinim', nome: 'Guaxinim', livre: false },
    { id: 'raposa', nome: 'Raposa', livre: false },
    { id: 'coruja', nome: 'Coruja', livre: false }
  ];
  // regiões do mapa: 1 pelagem, 2 pelagem clara, 3 olhos, 4 nariz/orelha, 5 jaqueta, 6 gola, 7 lenço, 8 metais, 9 calça, 10 botas, 11 bico das botas, 12 contorno
  var PARTES = [
    { id: 'pelo', nome: 'Pelagem', reg: [1], op: [['Marrom (Purim)', null], ['Cinza', '#6e6a72'], ['Laranja', '#c4672a'], ['Preto', '#2c2630'], ['Branco', '#d6cec2'], ['Caramelo', '#b07a3a'], ['Creme', '#c8a272'], ['Prata', '#9a9aa8'], ['Chocolate', '#6a3a24']] },
    { id: 'claro', nome: 'Focinho e peito', reg: [2], op: [['Branco (Purim)', null], ['Branco puro', '#f6f0e8'], ['Cinza', '#b4b4bc'], ['Creme', '#e6c48e'], ['Caramelo', '#d29a5a'], ['Escuro', '#5a4a44']] },
    { id: 'olhos', nome: 'Olhos', reg: [3], op: [['Azuis (Purim)', null], ['Verdes', '#4aa85a'], ['Âmbar', '#e0a030'], ['Mel', '#b07a30'], ['Roxos', '#8a5ac0'], ['Vermelhos', '#d04040'], ['Cinza', '#8a9aa8']] },
    { id: 'jaqueta', nome: 'Jaqueta', reg: [5], op: [['Couro marrom', null], ['Preta', '#2c2632'], ['Vermelha', '#a02a24'], ['Verde', '#3a6a3a'], ['Azul', '#2e4a80'], ['Bege', '#a08a68'], ['Roxa', '#5a3a7a'], ['Cinza', '#6a6a72']] },
    { id: 'gola', nome: 'Gola e punhos', reg: [6], op: [['Pelúcia creme', null], ['Branca', '#f0eee8'], ['Preta', '#2c2632'], ['Marrom', '#8a5a3a'], ['Cinza', '#a0a0a8'], ['Vermelha', '#b03a30']] },
    { id: 'lenco', nome: 'Lenço', reg: [7], op: [['Vermelho', null], ['Azul', '#2e5ac0'], ['Amarelo', '#e0b030'], ['Preto', '#2c2632'], ['Verde', '#30a050'], ['Roxo', '#8040c0'], ['Branco', '#f0eee8'], ['Sem lenço', 'sem']] },
    { id: 'calca', nome: 'Calça', reg: [9], op: [['Marrom', null], ['Preta', '#2c2632'], ['Jeans', '#3a5a8a'], ['Cinza', '#707078'], ['Bege', '#a89070'], ['Verde', '#4a5a3a']] },
    { id: 'botas', nome: 'Botas', reg: [10, 11], op: [['Marrons', null], ['Pretas', '#2c2632'], ['Cinza', '#707078'], ['Bege', '#b09a70'], ['Vermelhas', '#8a2a24']] }
  ];
  var DIG = '0123456789abcdefghijklmnopqrstuvwxyz';
  function padrao() { var p = { especie: 'gato' }; PARTES.forEach(function (t) { p[t.id] = 0; }); return p; }
  function codigo(p) { p = p || padrao(); return (p.especie || 'gato') + ':' + PARTES.map(function (t) { return DIG[Math.max(0, Math.min(t.op.length - 1, p[t.id] | 0))]; }).join(''); }
  function ler(c) {
    var p = padrao(); if (!c || typeof c !== 'string') return p; var m = c.split(':'); p.especie = m[0] || 'gato';
    PARTES.forEach(function (t, i) { var d = DIG.indexOf((m[1] || '')[i]); p[t.id] = d >= 0 && d < t.op.length ? d : 0; }); return p;
  }
  function original(c) { return !c || /^gato:0+$/.test(c); }
  // ---- cor: rampa a partir de uma cor base (sombra puxando pro vinho, luz puxando pro amarelo), igual à do ateliê ----
  function hexRgb(h) { h = h.replace('#', ''); return [parseInt(h.slice(0, 2), 16), parseInt(h.slice(2, 4), 16), parseInt(h.slice(4, 6), 16)]; }
  function lin(c) { c /= 255; return c <= 0.04045 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4); }
  function oklab(r, g, b) {
    r = lin(r); g = lin(g); b = lin(b);
    var l = Math.cbrt(0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b), m = Math.cbrt(0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b), s = Math.cbrt(0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b);
    return [0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s, 1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s, 0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s];
  }
  function oklch2rgb(L, C, h) {
    var a = C * Math.cos(h), b = C * Math.sin(h);
    var l = Math.pow(L + 0.3963377774 * a + 0.2158037573 * b, 3), m = Math.pow(L - 0.1055613458 * a - 0.0638541728 * b, 3), s = Math.pow(L - 0.0894841775 * a - 1.2914855480 * b, 3);
    var R = 4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s, G = -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s, B = -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s;
    function g(c) { c = Math.max(0, Math.min(1, c)); return Math.round(255 * (c <= 0.0031308 ? 12.92 * c : 1.055 * Math.pow(c, 1 / 2.4) - 0.055)); }
    return [g(R), g(G), g(B)];
  }
  function rampa(hex, n) {
    var o = oklab.apply(null, hexRgb(hex)), L0 = o[0], C0 = Math.hypot(o[1], o[2]), h0 = Math.atan2(o[2], o[1]), out = [];
    for (var i = 0; i < n; i++) {
      var t = n === 1 ? 0.5 : i / (n - 1), L = Math.max(0.08, Math.min(0.97, L0 + (t - 0.5) * 0.62)), h = h0 + (t - 0.5) * 0.55, C = C0 * (0.75 + 0.35 * Math.sin(Math.PI * t)) * (L > 0.85 ? 0.7 : 1);
      out.push(oklch2rgb(L, C, h));
    }
    return out;
  }
  // ---- folhas: guarda os pixels e o mapa de regiões uma vez; cada quadro é recolorido sob demanda ----
  var FOLHAS = new Map();   // img -> { base, reg, cores: {região: [rgb do escuro ao claro]} }
  function registrar(img, base, reg) {
    var d = base.data, r = reg.data, por = {};
    for (var i = 0; i < d.length; i += 4) { if (!d[i + 3] || !r[i]) continue; var k = (d[i] << 16) | (d[i + 1] << 8) | d[i + 2]; (por[r[i]] = por[r[i]] || new Set()).add(k); }
    var cores = {}; for (var id in por) cores[id] = Array.from(por[id]).map(function (k) { return [k >> 16, (k >> 8) & 255, k & 255]; }).sort(function (a, b) { return oklab(a[0], a[1], a[2])[0] - oklab(b[0], b[1], b[2])[0]; });
    FOLHAS.set(img, { base: base, reg: reg, cores: cores, w: base.width });
  }
  var TABS = new Map();   // código + folha -> tabela de troca por região
  function tabela(c, F) {
    var chave = c + '|' + F.w; if (TABS.has(chave)) return TABS.get(chave);
    var p = ler(c), tab = {};
    PARTES.forEach(function (t) {
      var op = t.op[p[t.id]]; if (!op || !op[1]) return;
      t.reg.forEach(function (id) {
        var src = F.cores[id]; if (!src || !src.length) return; var m = new Map();
        if (op[1] === 'sem') {   // sem lenço: o pescoço vira a pelagem clara da mesma claridade
          var cl = F.cores[2] || []; if (!cl.length) return;
          src.forEach(function (s, i) { m.set((s[0] << 16) | (s[1] << 8) | s[2], cl[Math.round(i * (cl.length - 1) / Math.max(1, src.length - 1))]); });
        } else {
          var rp = rampa(op[1], Math.max(3, src.length));
          src.forEach(function (s, i) { var j = src.length === 1 ? Math.floor(rp.length / 2) : Math.round(i * (rp.length - 1) / (src.length - 1)); m.set((s[0] << 16) | (s[1] << 8) | s[2], rp[j]); });
        }
        tab[id] = m;
      });
    });
    TABS.set(chave, tab); return tab;
  }
  var QUADROS = new Map();   // código -> WeakMap(quadro -> quadro recolorido)
  function quadro(s, c) {
    if (!s || !s.img || original(c)) return s; var F = FOLHAS.get(s.img); if (!F) return s;
    var por = QUADROS.get(c); if (!por) { por = new WeakMap(); QUADROS.set(c, por); }
    var r = por.get(s); if (r) return r;
    var tab = tabela(c, F), w = s.w, h = s.h, cv = document.createElement('canvas'); cv.width = w; cv.height = h;
    var x = cv.getContext('2d'), im = x.createImageData(w, h), o = im.data, b = F.base.data, g = F.reg.data, W = F.base.width;
    for (var yy = 0; yy < h; yy++) for (var xx = 0; xx < w; xx++) {
      var si = ((s.sy + yy) * W + (s.sx + xx)) * 4, di = (yy * w + xx) * 4; if (!b[si + 3]) continue;
      var cor = null, m = tab[g[si]]; if (m) cor = m.get((b[si] << 16) | (b[si + 1] << 8) | b[si + 2]);
      if (cor) { o[di] = cor[0]; o[di + 1] = cor[1]; o[di + 2] = cor[2]; } else { o[di] = b[si]; o[di + 1] = b[si + 1]; o[di + 2] = b[si + 2]; }
      o[di + 3] = b[si + 3];
    }
    x.putImageData(im, 0, 0);
    r = Object.assign({}, s, { img: cv, sx: 0, sy: 0 }); por.set(s, r); return r;
  }
  // carrega uma folha da paleta mestra com o mapa de regiões (para o criador de personagem)
  function carregarFolha(png, regPng) {
    function img(u) { return new Promise(function (ok, er) { var i = new Image(); i.onload = function () { ok(i); }; i.onerror = er; i.src = u; }); }
    return Promise.all([img(png), img(regPng)]).then(function (a) {
      function dados(i) { var c = document.createElement('canvas'); c.width = i.width; c.height = i.height; var x = c.getContext('2d'); x.drawImage(i, 0, 0); return x.getImageData(0, 0, i.width, i.height); }
      registrar(a[0], dados(a[0]), dados(a[1])); return a[0];
    });
  }
  window.KAT4AP = { ESPECIES: ESPECIES, PARTES: PARTES, padrao: padrao, codigo: codigo, ler: ler, original: original, registrar: registrar, quadro: quadro, carregarFolha: carregarFolha, CHAVE: 'kat4-aparencia-v1' };
})();
