const $ = (s, e = document) => e.querySelector(s), $$ = (s, e = document) => [...e.querySelectorAll(s)];
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const tramo = (p, a, b) => clamp((p - a) / (b - a));

$('#menu').onclick = e => e.target.setAttribute('aria-expanded', $('nav').classList.toggle('open'));

const io = new IntersectionObserver(es => es.forEach(e => e.isIntersecting && e.target.classList.add('in')), { threshold: .12 });
$$('.reveal').forEach(e => io.observe(e));

// Textos de una escena: uno visible por tramo
function pasos(sc, p) {
  const l = $$('.paso', sc), n = l.length;
  l.forEach((el, i) => {
    const a = i / n, b = (i + 1) / n;
    const o = Math.min(i === 0 ? 1 : tramo(p, a, a + .25 / n), i === n - 1 ? 1 : 1 - tramo(p, b - .2 / n, b));
    el.style.opacity = o; el.style.transform = `translateY(${(1 - o) * 30}px)`;
    el.classList.toggle('on', o > .5); el.style.visibility = o ? 'visible' : 'hidden';
  });
}

const mezcla = (a, b, t) => '#' + [1, 3, 5].map(i => Math.round(parseInt(a.substr(i, 2), 16) * (1 - t) + parseInt(b.substr(i, 2), 16) * t).toString(16).padStart(2, '0')).join('');

const escenas = {
  despegue(sc, p) {
    const c = $$('.capa', sc), n = c.length;
    c.forEach((img, i) => {
      const a = i / n, k = i ? tramo(p, a - .08, a + .04) : 1;
      img.style.opacity = i ? k : 1;
      img.style.clipPath = i ? `circle(${k * 150}% at 50% 55%)` : 'none';
      img.style.transform = `scale(${1.15 - .15 * tramo(p, a - .08, a + 1 / n)})`;
    });
    $('.estrellas', sc).style.opacity = tramo(p, .72, .9);
    $('#alt', sc).textContent = Math.round(p * 5200).toLocaleString('es-UY') + ' m';
    $('.baja', sc).style.opacity = 1 - p * 12;
  },
  nave(sc, p) {
    sc.style.setProperty('--abre', tramo(p, .04, .2));
    const z = $$('.amb', sc), f = $$('.ficha > div', sc);
    const i = Math.min(f.length - 1, Math.floor(tramo(p, .16, 1) * f.length));
    f.forEach((e, j) => e.hidden = j !== i);
    z.forEach(e => e.classList.toggle('on', i === 0 || e.dataset.i == i));
  },
  abordo(sc, p) {
    const k = [['#3d6694', '#f0c080', 22], ['#3b2f63', '#ef7d43', 55], ['#03040c', '#131c36', 105], ['#6d8fc0', '#f6cfa4', 38]];
    const x = p * (k.length - 1), i = Math.min(k.length - 2, Math.floor(x)), t = x - i;
    sc.style.setProperty('--c1', mezcla(k[i][0], k[i + 1][0], t));
    sc.style.setProperty('--c2', mezcla(k[i][1], k[i + 1][1], t));
    sc.style.setProperty('--sol', k[i][2] * (1 - t) + k[i + 1][2] * t);
    sc.style.setProperty('--noche', clamp(1 - Math.abs(p - .66) * 3.6));
  },
  hangar(sc, p) {
    const v = tramo(p, 0, .75) * 60;
    $('.num', sc).textContent = Math.round(v) + '%';
    $('#arco', sc).style.strokeDashoffset = 100 - v;
  },
  destino(sc, p) {
    const c = $$('.capa', sc), n = c.length;
    c.forEach((img, i) => {
      const a = i / n;
      img.style.opacity = i ? tramo(p, a - .08, a + .06) : 1;
      img.style.transform = `scale(${1 + tramo(p, a - .1, a + 1 / n) * .28})`;
    });
    $('#alt', sc).textContent = Math.round((1 - p) * 1500).toLocaleString('es-UY') + ' m';
  }
};

let pedido = false;
function pintar() {
  pedido = false;
  const h = innerHeight, max = document.documentElement.scrollHeight - h;
  document.body.style.setProperty('--p', max > 0 ? scrollY / max : 0);
  $('header').classList.toggle('solid', scrollY > 40);
  $$('.escena').forEach(sc => {
    const r = sc.getBoundingClientRect();
    const p = clamp(-r.top / Math.max(1, r.height - h));
    escenas[sc.id]?.(sc, p); pasos(sc, p);
  });
  const hero = $('.portada .capa'); if (hero) hero.style.setProperty('--y', scrollY * .3);
  const b = $('.bitacora');
  if (b) { const r = b.getBoundingClientRect(); b.style.setProperty('--r', clamp((h * .6 - r.top) / r.height)); }
}
const pedir = () => { if (!pedido) { pedido = true; requestAnimationFrame(pintar); } };
addEventListener('scroll', pedir, { passive: true }); addEventListener('resize', pedir);
pintar();

$$('canvas.estrellas').forEach(c => {
  c.width = 1600; c.height = 900; const g = c.getContext('2d');
  for (let i = 0; i < 380; i++) {
    g.fillStyle = `rgba(255,${240 + (i % 15)},220,${.25 + (i * 37 % 70) / 100})`;
    g.beginPath(); g.arc((i * 733) % 1600, (i * i * 53 + i * 17) % 520, (i % 13 ? .9 : 1.9), 0, 7); g.fill();
  }
});

// Tarjeta de embarque
const pase = $('#pase');
if (pase) {
  const g = pase.getContext('2d'), logo = new Image();
  const t = (s, x, y, f, c = '#ece6da') => { g.font = f; g.fillStyle = c; g.fillText(s, x, y, 740); };
  const mono = '400 20px "Space Mono", monospace';
  function dibujar() {
    const nombre = ($('#nombre').value.trim() || 'Tu nombre').toUpperCase().slice(0, 28);
    const cant = $('#cant').value, mes = $('#mes').value;
    const gr = g.createLinearGradient(0, 0, 1200, 520);
    gr.addColorStop(0, '#1b1810'); gr.addColorStop(.5, '#0b0b0b'); gr.addColorStop(1, '#171409');
    g.fillStyle = gr; g.fillRect(0, 0, 1200, 520);
    g.strokeStyle = '#d6b56d'; g.lineWidth = 2; g.strokeRect(22, 22, 1156, 476);
    g.setLineDash([8, 10]); g.beginPath(); g.moveTo(860, 22); g.lineTo(860, 498); g.stroke(); g.setLineDash([]);
    t('TARJETA DE EMBARQUE · LISTA DE ESPERA', 60, 80, mono, '#d6b56d');
    t('Avión en las Sierras', 60, 142, '500 56px "Cormorant Garamond", serif');
    t('PASAJERO', 60, 205, mono, '#98938a'); t(nombre, 60, 255, '500 46px "Cormorant Garamond", serif', '#f0dca6');
    [['VUELO', 'F-27', 60], ['DESTINO', 'MINAS, UY', 230], ['TRIPULACIÓN', cant, 480], ['FECHA SOÑADA', mes, 660]].forEach(([a, b, x]) => {
      t(a, x, 340, '400 16px "Space Mono", monospace', '#98938a'); g.font = '400 26px "Space Mono", monospace'; g.fillStyle = '#ece6da'; g.fillText(b, x, 378, 170);
    });
    t('Esta tarjeta no es una reserva ni un pasaje.', 60, 455, '300 18px Inter, sans-serif', '#98938a');
    if (location.protocol !== 'file:' && logo.complete && logo.naturalWidth) { /* abierto como archivo, el logo impediría descargar */ g.globalCompositeOperation = 'lighten'; g.drawImage(logo, 925, 70, 190, 204); g.globalCompositeOperation = 'source-over'; }
    let x = 910; [...(nombre + 'F27MINAS')].forEach(ch => { const w = ch.charCodeAt(0) % 4 + 2; if (x < 1125) { g.fillStyle = '#d6b56d'; g.fillRect(x, 350, w, 90); x += w + 4; } });
    t('34°S · 55°O', 945, 478, mono, '#d6b56d');
  }
  logo.onload = dibujar; logo.src = 'assets/img/logo.png';
  $('form').addEventListener('input', dibujar);
  $('form').addEventListener('submit', e => {
    e.preventDefault(); dibujar();
    const a = document.createElement('a'); a.download = 'embarque-avion-en-las-sierras.png'; a.href = pase.toDataURL('image/png'); a.click();
    $('#ok').textContent = 'Listo. Ahora mandales la imagen por mensaje en Instagram para anotarte.';
  });
  document.fonts.ready.then(dibujar); dibujar();
}
