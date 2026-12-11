---
name: "reels-flat-vector-pazos"
description: "Diseña y produce reels de Instagram en flat vector con escenarios (estilo PazOS): criterios de diseño, personajes, luz, profundidad, texto y render a MP4."
---

# Reels flat vector con escenarios (PazOS)

Usa esta skill para diseñar y producir un reel animado en el estilo aprobado por Mauricio para @paz.os_mx: escenas ilustradas en flat vector que cuentan una historia reconocible del dueño de un pequeño negocio, para empatizar y conectar. Aplica con voz en off (ElevenLabs) o sin voz (solo texto y música).

Antes de empezar, lee la voz de marca (doc del proyecto `claude/pazos-voice.md`, o `herramientas/agente/voice.md` en el repo `mauricioeliasri-rgb/pazos-contenido`). Si algo de esta skill choca con la voz de marca, gana la voz de marca.

Referencias de estilo: https://www.instagram.com/reel/DgsC3XLCRaK/ y https://www.instagram.com/reel/DgswzzUIPyk/. Plantilla técnica aprobada: `herramientas/reels/r03_inventario/` del repo (reel.html, render.py, frames.py, grain.png, logo.svg, fonts). Parte siempre de esa plantilla, no de cero.

## 1. Entrada: el guion

Necesitas del agente de marketing (o del usuario): título, rama (Miedo, Empatía, Educación, Entretenimiento), etapa del embudo (TOFU, MOFU, BOFU), palabra CTA y una lista de frases. Cada frase es una escena. Si no hay guion, escríbelo con esta estructura y muéstralo antes de producir:

1. Gancho (0–3 s): una situación reconocible del dueño, 4 a 10 palabras.
2. Problema: 2 o 3 escenas concretas (la caja que no cuadra, el anaquel vacío, la cena fría).
3. Giro: una frase que nombra la causa («El inventario a ojo falla justo cuando más vendes»).
4. Solución: lo que cambia con PazOS, solo funciones reales, con UI marcada EJEMPLO si no es captura real.
5. Resultado: la escena del problema, ahora resuelta (cierre emocional).
6. Cierre: logo, frase de marca y una sola acción («Comenta POS»).

En TOFU, PazOS aparece solo en la solución y el cierre. Nunca inventes resultados, clientes ni testimonios.

## 2. Formato fijo

- 1080×1920, 30 fps, H.264, de 15 a 35 s (ideal 25–30).
- Una escena por frase; cambia cada 2 a 4 s. Ninguna escena queda quieta.
- Zona segura: nada importante en los 250 px de arriba, los 380 px de abajo ni los 140 px de la derecha.
- Todo reel lleva voz (ElevenLabs, Silverio). Los cortes de escena y los textos siguen los silencios del audio (`ffmpeg -af silencedetect=n=-38dB:d=0.18`). Si la animación se diseñó para otra duración, se escala el tiempo de cada escena para que quepa en su frase.
- El guion trae, por frase, la indicación de voz y entrega: peso emocional, ritmo, pausas y palabras acentuadas. Las consecuencias van firmes y sobrias, más lentas, con pausa antes de la palabra clave y tono que cae al final; las pausas se escriben con la puntuación del texto para ElevenLabs.
- La música no se quema en el video; se agrega en Metricool.

## 3. Criterios de diseño

### 3.1 Paleta
- Fondos, muebles, ropa y UI en la familia azul: marino #0b1b3a, #16305f, #1e3f7a, #2a5298, azul #0a66ff, cielo #38bdf8, hielo #e6f0ff, claro #f8fafc / #dbe8fb, gris azulado #8ea3c7.
- Dentro de la ilustración se permiten: tonos de piel, cabello, luz cálida de lámparas (#ffd58a), comida (contenido de frascos #e7a85c / #c96b3c) y billetes.
- Rojo, verde o ámbar solo en un letrero o mockup cuando el dato lo pide (faltante, stock bajo). Nunca como fondo.
- Alterna escenas oscuras (problema, noche) y claras (solución, día): el cambio de luz marca el giro de la historia.

### 3.2 Escenarios que empatizan
- Cada escena es un lugar real del dueño: el mostrador, la bodega, la puerta del negocio, la mesa de la casa de noche, la cortina abajo.
- Una idea por escena; lo que dice el texto es lo que se ve.
- Incluye detalles que cuentan la historia sin palabras: reloj en 23:40, hueco con contorno de polvo en el anaquel, vapor que se apaga, campana de la puerta que se mueve.
- Letreros tipo píldora para el dato clave: marino con borde cielo, mayúsculas espaciadas, 34 px («23:40», «EXISTENCIA: 0», «VENTA PERDIDA»). Variante roja para pérdidas, azul llena (✓) para logros. Entran con rebote y flotan.

### 3.3 Lógica de los objetos (obligatorio)
Todo está donde estaría en la vida real y se usa como se usa:
- Las sillas van detrás de quien está sentado (el respaldo asoma a la altura de los hombros) o en la cabecera o los costados de la mesa, mirando hacia ella. Nunca delante de la mesa ni dando la espalda.
- Quien está detrás de un mostrador no enseña los pies por debajo: sus pies quedan por encima del borde inferior del mostrador (y = base del mostrador − 10 o más).
- La comida va sobre la mesa, la caja registradora sobre el mostrador, los frascos sobre las tablas del anaquel, las cajas apoyadas en el piso o en una tabla.
- Lo que una persona sostiene cuelga derecho de su mano (una bolsa no gira con el antebrazo).
- Los antebrazos de alguien que escribe en una mesa van encima de la mesa, no tapados por ella.
- Cada objeto que toca el piso proyecta sombra en el piso.

### 3.4 Personajes
Personajes planos y amables, sin rasgos de una persona real. Anatomía con proporción de cuerpo (coordenadas a escala 1, pies en y = 0):
- Zapatos: 62×26 en y −26 a 0.
- Piernas: dos piernas de 46×252 (y −268 a −16) que salen de la cadera, alineadas debajo del torso; nunca escondidas bajo el torso ni a un lado.
- Cadera: 116×66 (y −296 a −230), del color del pantalón, con cinturón.
- Torso: 144×196 (y −470 a −274), hombros redondeados (rx 54), con textura de tela.
- Cuello: 34×46; cabeza: círculo r 58 con centro en y −552; orejas, cejas, ojos con brillo, nariz, mejillas y boca expresiva (sonrisa, grande, plana, triste, «O», cansado con párpados).
- Brazos: brazo superior de 112 y antebrazo de 110 con mano, articulados en hombro (±62, −452) y codo. Para brazos que van hacia la cámara, acorta el brazo superior (escala vertical 0.6).
- Sentado: el tronco baja 40, se ven espinillas y rodillas, la mesa queda unos 300 px sobre los pies y el respaldo de la silla asoma sobre los hombros.
- Caminando: piernas que oscilan desde la cadera, brazos en sentido contrario, rebote suave del cuerpo. Quien se aleja hacia el fondo se hace más chico y sube en el piso.
- Siempre respiran (oscilación leve) y cambian de expresión con la historia.
- Reparto base: dueño (piel #c68a5e, camisa azul, mandil marino), clienta (cabello largo, camisa cielo), señor mayor (cabello gris, bigote). Más personas, mismo sistema.

### 3.5 Profundidad
Cada escena tiene al menos tres planos, cada uno en un grupo con `data-d`:
- Fondo (`data-d` 0.4–0.5): pared, ventana, anaquel lejano; más oscuro o desenfocado (blur 2–9).
- Plano medio (`data-d` 1): personajes y muebles principales.
- Primer plano (`data-d` 1.5–1.7): un objeto desenfocado (cajas, bokeh de foquitos) que pasa por delante.
- La cámara hace un acercamiento lento (zoom 1 → 1.04–1.08) y un paneo; cada plano se mueve según su `data-d` (paralaje).
- El piso tiene perspectiva (líneas que convergen hacia un punto sobre el horizonte) y sombra de contacto donde se une con la pared.
- Pared y piso se dibujan más anchos que el cuadro (x −300 a 1380) para que el paneo no deje bordes.

### 3.6 Luz y sombra
- Una fuente de luz clara por escena: ventana (de día, con rayo de luz en el piso), foco colgante (que se balancea y mueve sombras), lámpara de escritorio (cono cálido sobre la mesa), luna o anuncio de noche.
- Conos y resplandores con degradado y `mix-blend-mode: screen`; mancha de luz en el piso bajo la fuente.
- Cada objeto lleva su lado iluminado y su lado en sombra (degradado claro → transparente → oscuro según de dónde viene la luz); la cabeza lleva sombreado radial.
- Sombras proyectadas: elipses oscuras con blur (opacidad 0.3–0.5), desplazadas en dirección contraria a la luz; las tablas proyectan sombra debajo; en escenas de noche, la silueta de la persona se proyecta en la pared.
- Viñeta suave en escenas oscuras, centrada en la fuente de luz.

### 3.7 Texturas animadas
- Madera con veta (mostradores, mesas, anaqueles), tela con trama (ropa, sillas), cartón con canal (cajas), ladrillo (bodega), papel tapiz suave (paredes), metal (racks).
- Se hacen con patrones SVG superpuestos con baja opacidad y se mueven poco a poco cada cuadro (`patternTransform`).
- Un brillo recorre las superficies brillantes (mostrador, mesa, teléfono).
- Grano fino en toda la imagen (grain.png con opacidad 0.07, en modo overlay, que cambia de posición cada cuadro).
- La textura acompaña, no ensucia: el dibujo debe leerse igual sin ella.

### 3.8 Texto en pantalla
- Arriba y centrado (desde y = 250), Manrope 700 a 74 px, interlineado 1.14, máximo 3 líneas.
- Aparece palabra por palabra (en el primer 40% del tiempo de la frase), sube 20 px al entrar y se desvanece al final.
- La palabra clave va en negritas (blanca en escenas oscuras, marino en claras); en el giro y la solución va dentro de un bloque azul #0a66ff.
- Sombra de texto suave para que se lea sobre cualquier fondo; la pared se aclara u oscurece arriba para dar contraste.
- Diálogos entre «comillas españolas». Siglas en mayúsculas en pantalla (POS, ERP).

### 3.9 UI de PazOS en escena
- Tarjetas y pantallas solo de funciones reales (corte de caja, cobro guardado, inventario, alertas), con la etiqueta EJEMPLO visible si no es captura real.
- Entran con rebote; los números se animan (contador que baja, barra que se llena). Estado de alerta en ámbar o rojo solo dentro de la tarjeta.
- Un teléfono o tableta sostenido por una mano con dedos por encima del borde da profundidad.

### 3.10 Cierre
Fondo claro con resplandor cielo, logo de 200 px con sombra azul, «Paz**OS**», una frase de marca (Instrument Serif itálica en la palabra clave), botón «Comenta [PALABRA]» que late y la línea «y te mandamos la demo de 14 días». Destellos ✦ suaves.

## 4. Voz (si el reel lleva voz)
- ElevenLabs, voz «Silverio – Mexican Spanish», el texto pegado en un solo párrafo.
- Siglas escritas como se pronuncian: POS → «pos», ERP → «e erre pe». Números con letra.
- Si pasa de 35 s: `silenceremove=stop_periods=-1:stop_duration=0.32:stop_threshold=-40dB,atempo=1.12`.
- Los cortes de escena y los textos se sincronizan con los silencios detectados.

## 5. Producción técnica
1. Copia la plantilla `herramientas/reels/r03_inventario/` a una carpeta nueva (`reels/rNN_tema/`).
2. En `reel.html`, una `<section class="sc">` por escena con su SVG; arma las escenas con las piezas de la plantilla: `room`, `counter`, `shelf`, `jar`, `cbox`, `pendant`, `glow`, `shadow`, `person`, `pose`, `walk`, `face`, `breathe`, `cam`, `popPill`.
3. Define `SC` (inicio de cada escena), `CAP` (frases con inicio, fin, palabras clave, tema claro u oscuro y si va resaltada) y `window.DUR`.
4. Toda la animación vive en `render(T)`, que dibuja el cuadro exacto del segundo T. Nada de animaciones CSS por tiempo real.
5. Revisa 6 a 9 cuadros clave a tamaño completo con `frames.py` (los momentos con más cosas en pantalla) antes de renderizar todo.
6. `render.py`: Playwright con Chrome headless, captura JPEG q92 cuadro por cuadro, un MP4 por escena (libx264, crf 18, preset veryfast, yuv420p, 30 fps), archivo temporal que se renombra al terminar. Acepta números de escena como argumentos para rehacer solo esas.
7. Une con `ffmpeg -f concat -safe 0 -i list.txt -c copy -movflags +faststart`. Con voz: `-map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k`.
8. Portada: un cuadro del gancho con el texto completo (`-ss 2.0 -frames:v 1`).

Ids únicos: cada id del SVG debe ser único en todo el documento (un grupo contenedor no puede llamarse igual que un frasco).

## 6. Revisión antes de entregar
Mira los cuadros clave y confirma:
- [ ] Cada escena tiene fondo, plano medio y primer plano, y se mueve.
- [ ] Hay una fuente de luz clara y las sombras van en la dirección contraria.
- [ ] Las texturas se ven y se mueven sin ensuciar.
- [ ] Sillas, mesas, mostradores y objetos están en su lugar lógico; nadie enseña los pies debajo de un mostrador; los brazos sobre la mesa se ven.
- [ ] Todos los cuerpos tienen cabeza, cuello, torso, cadera, piernas y pies en proporción.
- [ ] El texto no sale de la zona segura, se lee completo y no lo tapa nada.
- [ ] Ningún paneo deja bordes vacíos.
- [ ] Solo azules fuera de las excepciones; UI con EJEMPLO; solo funciones reales.
- [ ] Duración entre 15 y 35 s y cada frase con tiempo para leerse.

## 7. Entrega
- Envía el MP4 y la portada al usuario con una línea por escena (qué pasa) y lo que conviene revisar.
- Guarda el código del reel en el repo (`herramientas/reels/rNN_tema/`), sin el video. El video y la portada se suben a la carpeta de la semana solo cuando se va a programar.
- No programes ni publiques nada en Metricool sin la aprobación del usuario. Al programar: tipo REEL, portada (`videoThumbnailUrl`), música en Metricool y, si hay clips de IA, `isAiGenerated`.