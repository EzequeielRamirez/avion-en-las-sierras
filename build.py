#!/usr/bin/env python3
"""Genera las páginas HTML. Editá los textos acá y corré: python3 build.py"""
from pathlib import Path

ROOT = Path(__file__).parent
IG = "https://www.instagram.com/avionenlassierras/"
MAPA = "https://www.google.com/maps/search/?api=1&query=Ruta+12+y+Ruta+60,+Lavalleja,+Uruguay"
PLANE = '<svg viewBox="0 0 64 40" aria-hidden="true"><path d="M2 30l4-1 12-4 14-5-12-14 5-1 18 9 12-4c5-1 8 0 7 3-1 2-4 3-8 5L16 31 4 33zM8 27L3 17l4-1 8 8z"/></svg>'
PAGES = [("index", "Despegue"), ("historia", "Bitácora"), ("nave", "La nave"), ("a-bordo", "A bordo"),
         ("hangar", "Hangar"), ("destino", "Destino"), ("embarque", "Embarque"), ("tripulacion", "Tripulación")]


def img(n, alt="", cls="", lazy=True):
    l = ' loading="lazy"' if lazy else ""
    ext = "png" if n == "logo" else "jpg"
    return f'<img src="assets/img/{n}.{ext}" alt="{alt}" class="{cls}"{l}>'


def foto(n, alt, cls=""):
    return f'<figure class="foto reveal {cls}">{img(n, alt)}</figure>'


def head(k, t, p=""):
    return f'<div class="reveal"><span class="kicker">{k}</span><h2>{t}</h2>' + (f'<p style="margin-top:1.2rem;max-width:56ch">{p}</p>' if p else "") + "</div>"


def portada(n, alt, k, t, p):
    return f'''<section class="portada">{img(n, alt, "capa", False)}<div class="velo"></div>
<div class="wrap"><span class="kicker">{k}</span><h1>{t}</h1><p>{p}</p></div></section>'''


def paso(k, t, p="", extra=""):
    return f'<div class="paso"><span class="kicker">{k}</span><h2>{t}</h2><p>{p}</p>{extra}</div>'


def page(slug, title, desc, body):
    i = [s for s, _ in PAGES].index(slug)
    ns, nt = PAGES[(i + 1) % len(PAGES)]
    cur = ' aria-current="page"'
    nav = "".join(f'<a href="{s}.html"{cur if s == slug else ""}>{t}</a>' for s, t in PAGES)
    html = f'''<!DOCTYPE html>
<html lang="es-UY"><head><meta charset="utf-8"><meta name="robots" content="noindex"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · Avión en las Sierras</title><meta name="description" content="{desc}"><meta name="theme-color" content="#0a0a0b">
<meta property="og:title" content="{title} · Avión en las Sierras"><meta property="og:image" content="assets/img/r5.jpg">
<link rel="icon" href="assets/img/logo.png">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&family=Inter:wght@300;400&family=Space+Mono&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css"></head><body>
<header><a class="marca" href="index.html">{PLANE}<span>Avión en las Sierras</span></a>
<button id="menu" aria-expanded="false">MENÚ</button><nav>{nav}</nav></header>
<main>{body}</main>
<a class="siguiente" href="{ns}.html"><span class="kicker">Siguiente tramo →</span><h2>{nt}</h2></a>
<footer><div class="wrap">{img("logo", "Logo Avión en las Sierras")}<p>Ruta 12, a metros de Ruta 60 · Minas, Lavalleja, Uruguay<br>Proyecto en construcción.</p>
<p><a href="{IG}" target="_blank" rel="noopener">Instagram @avionenlassierras ↗</a></p></div></footer>
<div class="vuelo"><i></i>{PLANE}</div>
<script src="assets/app.js"></script></body></html>'''
    (ROOT / f"{slug}.html").write_text(html, encoding="utf-8")


# 1. DESPEGUE
capas = [("abandono", "El Fokker F-27 abandonado", ""), ("plano", "Plano dibujado a mano", "filter:invert(1) sepia(1) saturate(1.7) brightness(.8)"),
         ("camion-minas", "El avión llegando a Minas", ""), ("r6", "Render del hotel avión terminado", ""),
         ("r5", "Render nocturno", "filter:brightness(.42) saturate(1.3) hue-rotate(-8deg) contrast(1.15)")]
layers = "".join(f'<img class="capa" src="assets/img/{n}.jpg" alt="{a}" style="{s}">' for n, a, s in capas)
page("index", "Despegue", "Dormí dentro de un Fokker F-27 en las sierras de Minas, Uruguay.", f'''
<section class="escena" id="despegue" style="--h:600vh"><div class="fija">{layers}
<canvas class="estrellas" style="mix-blend-mode:screen"></canvas><div class="velo"></div>
<div class="hud">Vuelo F-27 · UY<b id="alt">0 m</b>altitud</div>
<div class="paso"><span class="kicker">Minas, Uruguay</span><h1>El avión que<br>volvió a <em>despegar</em></h1><p>Un Fokker F-27 de la Fuerza Aérea Uruguaya se está transformando en un lugar para dormir en las sierras.</p></div>
{paso("01 · El sueño", "Primero fue <em>un dibujo</em>", "Planos a mano, medidas y una idea que parecía un delirio.")}
{paso("02 · El traslado", "Y un día, <em>voló por tierra</em>", "Grúas, camiones y la ruta cortada para llevarlo hasta Lavalleja.")}
{paso("03 · El destino", "Un avión sobre <em>la piscina</em>", "Así está proyectado: la nave elevada, con deck y agua climatizada debajo.")}
{paso("04 · Pronto", "Tu noche <em>entre las alas</em>", "Inauguración prevista para diciembre de 2027.", '<p><a class="btn full" href="embarque.html">Quiero embarcar</a></p>')}
<span class="baja">BAJÁ PARA DESPEGAR ↓</span></div></section>
<section class="pad"><div class="wrap">{head("En números", "Una nave de verdad, <em>una sola</em>")}
<div class="datos reveal" style="margin-top:3rem"><div><b>25 m</b><span>de fuselaje</span></div><div><b>32 m²</b><span>de interior</span></div>
<div><b>5 ha</b><span>de sierras</span></div><div><b>12 min</b><span>desde Minas</span></div></div></div></section>
<section class="pad"><div class="wrap dos">{foto("r7", "Render de la piscina bajo el avión", "ancha")}
{head("La experiencia", "No es un hotel.<br>Es <em>tu avión</em>.", "Un hospedaje privado de experiencia, pensado para tener las sierras, el fuego y el cielo para vos. <br><br><a class='btn' href='a-bordo.html'>Subir a bordo</a>")}</div></section>''')

# 2. BITÁCORA
hitos = [("Capítulo 1", "Treinta años <em>mirando la ruta</em>", "El Fokker pasó unas tres décadas al costado de la Ruta Interbalnearia, en Neptunia. Miles de personas lo vieron al pasar.", "ruta"),
         ("Capítulo 2", "Alguien lo vio <em>distinto</em>", "Martín Guerra, de El Rey del Poliuretano, vio ahí un lugar para vivir una noche inolvidable.", "abandono"),
         ("Capítulo 3", "Buscar <em>el cerro</em>", "Recorrió terreno tras terreno hasta encontrar uno donde el avión se viera desde la ruta sin perder privacidad.", "escalera"),
         ("Capítulo 4", "Levantar <em>vuelo</em>", "Hubo que separar las alas, traer grúas y coordinar cortes y permisos para sacarlo.", "grua"),
         ("Capítulo 5", "La caravana", "El fuselaje cruzó la ruta sobre un camión, ante la sorpresa de todos.", "ruta-aerea"),
         ("Capítulo 6", "Llegada a <em>las sierras</em>", "La nave ya está en la chacra, esperando su lugar definitivo.", "camion-minas")]
page("historia", "Bitácora", "La historia del Fokker F-27 y el sueño de Martín Guerra.", portada("grua", "Grúa levantando el avión", "Bitácora de vuelo", "Lo que empezó como un <em>sueño</em>", "La historia de cómo un avión olvidado emprendió su último gran viaje.") +
     '<section class="pad"><div class="wrap bitacora"><div class="ruta"><i></i>' + PLANE + '</div>' +
     "".join(f'<article class="hito dos">{head(k, t, p)}{foto(f, t.replace("<em>", "").replace("</em>", ""))}</article>' for k, t, p, f in hitos) + "</div></section>")

# 3. LA NAVE
ventanas = "".join(f'<ellipse cx="{x}" cy="215" rx="9" ry="12" fill="#0a0a0b" stroke="#d6b56d"/>' for x in range(300, 900, 55))
zonas = [(1, 190, 210, "SUITE"), (2, 410, 130, "BAÑO"), (3, 550, 230, "LIVING"), (4, 790, 180, "COCINA")]
amb = "".join(f'<g class="amb" data-i="{i}"><rect x="{x}" y="184" width="{w}" height="78" fill="#d6b56d" fill-opacity=".16" stroke="#d6b56d"/><text x="{x + w / 2}" y="290" text-anchor="middle" fill="#f0dca6" font-family="Space Mono,monospace" font-size="17" letter-spacing="3">{n}</text></g>' for i, x, w, n in zonas)
muebles = '<g stroke="#ece6da" stroke-width="2" fill="none" opacity=".7"><path d="M215 252v-30h130v30M215 232h38v-10M430 258v-45h38v45M505 258a22 16 0 0044 0z M585 255v-28h120v28M720 252h45M742 252v-14M810 258v-40h140v40M850 218v40M905 218v40"/></g>'
casco = "M70 225 Q75 170 190 165 L960 165 Q1075 175 1130 235 Q1100 270 1000 272 L330 272 Q180 262 70 225Z"
cola = "M95 195 L130 40 L195 40 L265 168"
svg = f'''<svg viewBox="0 -20 1200 360" role="img" aria-label="Corte ilustrativo del avión">
<path d="{cola}" fill="#17161a" stroke="#d6b56d" stroke-width="2"/><path d="{casco}" fill="#121214" stroke="#d6b56d" stroke-width="2"/>
{amb}{muebles}<g class="tapa"><path d="{casco}" fill="#26242a" stroke="#ece6da" stroke-width="2"/>{ventanas}
<path d="M1040 188l55 28h-62zM480 165q20-42 130-38h60l30 38z" fill="#0a0a0b" stroke="#d6b56d"/></g></svg>'''
fichas = [("Un Fokker F-27", "Seguí bajando para abrir el fuselaje y recorrerlo por dentro."), ("Dormitorio en suite", "El descanso, dentro de la curva original del avión."),
          ("Baño", "Baño privado dentro de la nave."), ("Living", "Para mirar las sierras desde las ventanillas."), ("Cocina", "Cocina chica para no tener que aterrizar.")]
page("nave", "La nave", "El Fokker F-27 por dentro y sus medidas.", f'''
<section class="escena" id="nave" style="--h:500vh"><div class="fija corte">{svg}
<div class="ficha">''' + "".join(f'<div{" hidden" if i else ""}><h3>{t}</h3><p>{p}</p></div>' for i, (t, p) in enumerate(fichas)) + f'''</div>
<small class="muted">Distribución ilustrativa. El diseño final puede cambiar.</small></div></section>
<section class="pad"><div class="wrap">{head("Ficha técnica", "Según los <em>planos</em> del proyecto")}
<div class="datos reveal" style="margin:3rem 0"><div><b>25 m</b><span>largo exterior</span></div><div><b>2,8 m</b><span>diámetro aprox.</span></div><div><b>32 m²</b><span>interior habitable</span></div><div><b>2,5 m</b><span>altura sobre el suelo</span></div></div>
{foto("plano", "Plano lateral dibujado a mano", "ancha")}</div></section>
<section class="pad"><div class="wrap dos">{foto("planta", "Boceto de la planta", "ancha")}{head("El diseño", "Del papel <em>al cerro</em>", "El equipo trabaja los bocetos, la composición del entorno y la ubicación de cada elemento para que el avión y el paisaje se vean como uno solo.")}</div></section>''')

# 4. A BORDO
estrellas = '<canvas class="estrellas"></canvas>'
vent = "".join(f'<circle class="ventana" cx="{x}" cy="96" r="6"/>' for x in range(190, 480, 32))
page("a-bordo", "A bordo", "Cómo va a ser una estadía en el avión: piscina, fuego y cielo de sierra.", f'''
<section class="escena" id="abordo" style="--h:500vh"><div class="fija"><div class="cielo"></div><div class="sol"></div>{estrellas}
<svg class="cielo-avion" viewBox="0 0 620 220" aria-hidden="true"><path d="M20 95L45 15h45l50 62h380q70 5 90 40q-15 18-60 18H150Q60 125 20 95zM270 62h180l10 15H260zM190 130h12v75h-12zM470 130h12v75h-12zM150 205h370v8H150z"/>{vent}</svg>
<svg class="sierra" viewBox="0 0 1200 300" preserveAspectRatio="none"><path fill="#1b1a22" d="M0 150L170 70l150 80 190-110 180 100 170-70 180 90 160-60v200H0z"/><path fill="#0a0a0b" d="M0 230q200-80 400-30t420-20 380 10v110H0z"/></svg>
{paso("Tarde", "Llegás y <em>aterrizás</em>", "Ruta 12, tranquera abierta y el avión recortado contra las sierras.")}
{paso("Atardecer", "Agua tibia <em>bajo las alas</em>", "Piscina climatizada con jacuzzi, justo debajo de la nave.")}
{paso("Noche", "Fuego, parrilla y <em>estrellas</em>", "Barbacoa aparte, y las ventanillas encendidas sobre el cerro.")}
{paso("Amanecer", "Despertás <em>en las nubes</em>", "Café con las sierras de Minas del otro lado de la ventanilla.")}
</div></section>
<section class="pad"><div class="wrap">{head("Lo proyectado", "Todo lo que va a <em>tener</em>")}
<div class="datos reveal" style="margin:3rem 0"><div><b>Suite</b><span>baño privado, living y cocina</span></div><div><b>Piscina</b><span>climatizada con jacuzzi</span></div><div><b>Barbacoa</b><span>parrilla y espacio aparte</span></div><div><b>Hasta 8</b><span>personas, aproximadamente</span></div></div>
<div class="dos">{foto("r8", "Render de la piscina", "ancha")}{foto("r11", "Render del interior de la barbacoa", "ancha")}</div>
<div class="dos" style="margin-top:1.5rem">{foto("r14", "Render del deck", "ancha")}{foto("r9", "Render del comedor de la barbacoa", "ancha")}</div>
<p class="muted" style="margin-top:1rem;font-size:.85rem">Imágenes de proyecto (renders). El resultado final puede variar.</p></div></section>''')

# 5. HANGAR
etapas = [("Etapa 1", "La idea", "Medidas, bocetos y números sobre la mesa.", "planos-mesa", "Completada"),
          ("Etapa 2", "El terreno", "Un cerro con vista, sobre Ruta 12.", "sierras", "Completada"),
          ("Etapa 3", "Planificación", "Replanteo, limpieza de la punta del cerro y más metros para que el avión pudiera entrar.", "cerro", "Completada"),
          ("Etapa 4", "Traslado", "Del depósito en Montevideo hasta Minas.", "carga", "Completada"),
          ("Etapa 5", "La obra", "Habilitaciones, estructura, montaje y terminaciones.", "excavadora", "En curso")]
page("hangar", "Hangar", "Avance de obra del Avión en las Sierras.", f'''
<section class="escena" id="hangar" style="--h:260vh"><div class="fija medidor"><div>
<span class="kicker">Hangar · estado de la nave</span>
<svg viewBox="0 0 200 110"><path d="M10 100a90 90 0 01180 0" fill="none" stroke="#26242a" stroke-width="6"/><path id="arco" d="M10 100a90 90 0 01180 0" fill="none" stroke="#d6b56d" stroke-width="6" pathLength="100" stroke-dasharray="100" stroke-dashoffset="100"/></svg>
<div class="num">0%</div><h3>de avance</h3><p class="muted">Inauguración prevista: diciembre de 2027</p></div></div></section>
<section class="pad"><div class="wrap">{head("Etapas", "La obra, <em>paso a paso</em>")}<div style="margin-top:3rem">''' +
     "".join(f'<article class="etapa">{head(k, t, f"<span class=tag>{s}</span><br>{p}")}{foto(f, t, "ancha")}</article>' for k, t, p, f, s in etapas) +
     f'''</div><p class="reveal" style="text-align:center;margin-top:3rem"><a class="btn" href="{IG}" target="_blank" rel="noopener">Ver el avance en Instagram</a></p></div></section>''')

# 6. DESTINO
dl = "".join(f'<img class="capa" src="assets/img/{n}.jpg" alt="{a}">' for n, a in [("cerro", "Vista aérea del cerro"), ("campo", "Vista del terreno"), ("sierras", "Las sierras de Minas")])
page("destino", "Destino", "Dónde queda: Ruta 12 y Ruta 60, Minas, Lavalleja.", f'''
<section class="escena" id="destino" style="--h:400vh"><div class="fija">{dl}<div class="velo"></div>
<div class="hud">Descenso · 34°S 55°O<b id="alt">1.500 m</b></div>
<div class="paso"><span class="kicker">Destino</span><h1>Minas, <em>Lavalleja</em></h1><p>Bajá para iniciar el descenso.</p></div>
{paso("Aproximación", "Cinco hectáreas <em>de cerro</em>", "Sobre Ruta 12, a pocos metros de Ruta 60.")}
{paso("Aterrizaje", "Sierra, silencio <em>y cielo</em>", "A unos 12 minutos de la ciudad de Minas.", f'<p><a class="btn full" href="{MAPA}" target="_blank" rel="noopener">Abrir en Google Maps</a></p>')}
</div></section>
<section class="pad"><div class="wrap">{head("Cómo llegar", "Cerca de todo, <em>lejos del ruido</em>")}
<div class="datos reveal" style="margin-top:3rem"><div><b>12 min</b><span>ciudad de Minas</span></div><div><b>5 min</b><span>Parque de Vacaciones UTE-Antel</span></div><div><b>Ruta 12</b><span>a metros de Ruta 60</span></div></div></div></section>''')

# 7. EMBARQUE
meses = "".join(f"<option>{m}</option>" for m in ["DIC 2027", "ENE 2028", "FEB 2028", "MAR 2028", "OTOÑO 2028", "SIN FECHA"])
page("embarque", "Embarque", "Anotate para ser de los primeros en dormir en el avión.", portada("r12", "Render del interior", "Embarque", "Reservá tu <em>lugar en la fila</em>", "Todavía no se toman reservas. Generá tu tarjeta de embarque y mandala por Instagram para que sepan que querés subir.") + f'''
<section class="pad"><div class="wrap dos"><form>
<label>Tu nombre<input id="nombre" maxlength="28" required autocomplete="name" placeholder="Nombre y apellido"></label>
<label>¿Cuántos suben?<select id="cant"><option>1</option><option selected>2</option><option>3</option><option>4</option><option>5 A 8</option></select></label>
<label>Fecha soñada<select id="mes">{meses}</select></label>
<button class="btn full">Descargar mi tarjeta</button>
<a class="btn" href="https://ig.me/m/avionenlassierras" target="_blank" rel="noopener">Enviar mensaje en Instagram</a>
<p id="ok" role="status" style="color:var(--oro)"></p></form>
<div><canvas id="pase" width="1200" height="520" aria-label="Vista previa de tu tarjeta de embarque"></canvas>
<p class="muted" style="font-size:.85rem;margin-top:1rem">Tus datos no se guardan ni se envían: la tarjeta se arma en tu dispositivo. El precio todavía no está definido.</p></div></div></section>''')

# 8. TRIPULACIÓN
marcas = [("El Rey del Poliuretano", "Impulsor del proyecto", "https://elreydelpoliuretano.com/"), ("Universo Containers", "Auspiciante", "https://universocontainers.com.uy/"),
          ("LT Hierros", "Auspiciante", "https://www.instagram.com/lthierros_/"), ("Tecvinyl", "Auspiciante", "https://www.tecvinyl.com/"),
          ("Piscinas Tankes", "Piscina", "https://piscinas.tankes.com.uy/"), ("Tankes", "Auspiciante", "https://tankes.com.uy/"),
          ("M&amp;M Aberturas", "Aberturas de aluminio", "https://www.google.com/maps/search/?api=1&query=M%26M+Aberturas+Uruguay"), ("San Marino", "Auspiciante", "https://www.sanmarino.com.uy/")]
page("tripulacion", "Tripulación", "Las marcas que hacen posible el Avión en las Sierras.", portada("llegada", "Equipo mirando el avión", "Tripulación", "Nadie vuela <em>solo</em>", "Las empresas y personas que están haciendo que esta nave vuelva a tener vida.") +
     '<section class="pad"><div class="wrap"><div class="placa reveal">' + head("Placa de honor", "Hacen posible <em>este vuelo</em>") + "<ul>" +
     "".join(f'<li><a href="{u}" target="_blank" rel="noopener"><b>{n}</b><span>{d}</span></a></li>' for n, d, u in marcas) +
     f'''</ul></div><div class="reveal" style="text-align:center;margin-top:5rem"><h2>¿Tu marca quiere <em>subir</em>?</h2><p style="margin:1rem 0 2rem">Escribinos y sumate a la tripulación.</p><a class="btn full" href="https://ig.me/m/avionenlassierras" target="_blank" rel="noopener">Contactar</a></div></div></section>''')

print("OK", len(PAGES), "páginas")
