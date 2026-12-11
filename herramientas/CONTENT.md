# /content · Producción y programación semanal de @paz.os_mx

Se corre **cada domingo**. Produce y programa la **semana objetivo**: del sábado siguiente (domingo + 6 días) al viernes (domingo + 12 días). Ejemplo: domingo 29 nov → semana del sáb 5 al vie 11 dic.

Roles:
- **Agente de marketing:** dueño del plan (hoja de Sheets + guion). Sigue `agente/voice.md`: estrategia de 3 fases, 4 ramas (Miedo, Empatía, Educación, Entretenimiento) y embudo (TOFU, MOFU, BOFU).
- **Diseñador de contenido:** crea las piezas con el kit de marca y las programa.

Investigación en Instagram (ver reels de otras cuentas): solo con el navegador integrado, a ritmo humano (máximo 10 reels por sesión), sin llamar APIs internas y, de preferencia, con una cuenta personal de Mauricio y no con @paz.os_mx.

Reglas que nunca cambian: **todo en español de México** (guiones, texto en pantalla, voz, captions y textos alternativos), aunque las instrucciones lleguen en inglés; máximo 20 publicaciones al mes en Metricool entre todas las redes (cada red cuenta aparte: un reel en Instagram y en TikTok son 2; solo cuenta lo publicado y lo que pase de 20 no se publica); cada semana lleva reels y posts intercalados; reels animados en flat vector con escenarios (skill `reels-flat-vector-pazos`, copia en `herramientas/reels/SKILL_reels_flat_vector.md`), sin nadie a cámara; nunca inventar resultados, clientes ni testimonios; solo funciones reales de PazOS; datos con fuente verificable; tono de aliado, de tú; sin rayas largas (—) en los textos que se publican.

---

## 0. Preparar el entorno (la sesión empieza en limpio)

```bash
# repo (pide acceso de escritura con add_repo si no está en la sesión: owner mauricioeliasri-rgb, repo pazos-contenido)
git clone https://github.com/mauricioeliasri-rgb/pazos-contenido.git /home/claude/pazos-contenido
mkdir -p /home/claude/pazos ~/.claude/instagram
cp -r /home/claude/pazos-contenido/herramientas/kit /home/claude/pazos-contenido/herramientas/semana* /home/claude/pazos-contenido/herramientas/reels /home/claude/pazos/
cp /home/claude/pazos-contenido/herramientas/agente/*.md ~/.claude/instagram/
pip install --break-system-packages playwright pillow >/dev/null 2>&1
ls /usr/bin/google-chrome || python3 -m playwright install chromium
```
El código de las plantillas usa rutas absolutas `/home/claude/pazos/semanaN/build/` y relativas `../../kit/...`: respeta esa estructura.

Lee completos antes de empezar:
- `~/.claude/instagram/voice.md` (estrategia, ramas, embudo, diseño, publicación).
- El kit de marca: artifact `https://claude.ai/artifact/D6czfqZZJiAZFRmeJB6KdP` (slug `61f690a6-f5bb-4e8a-8a2a-840f8219db0e`), `project/README.md`, en especial "Portadas: solo azules" y "Composición tech", y el grupo de assets "Ejemplos".
- Si la sesión tiene el proyecto "DEVACTA COMPANY", el doc `claude/pazos-voice.md` es la copia vigente de voice.md: si difiere, gana el doc del proyecto.

## 0.5 Medir y evaluar los ganchos (agente de marketing)

Antes de planear, lee `herramientas/agente/ganchos.md` entero y síguelo:
1. Con `getAnalyticsDataByMetrics` (brandId 8097261) mide en Metricool cada reel y post que ya cumplió 7 días de publicado y no tiene fila en la bitácora (o la tiene sin datos de 7 días). Usa las métricas de la sección 3 (reels: IGRE02, IGRE06, IGRE03, IGRE23, IGRE11, IGRE28, IGRE30, IGRE27, IGRE24, IGRE21, IGRE12, IGRE07, IGRE29; posts: IGPO02, IGPO06, IGPO03, IGPO28, IGPO14, IGPO15, IGPO27, IGPO08, IGPO29, IGPO13). Relaciona cada pieza con su gancho por fecha, hora y texto, usando la hoja del plan.
2. Revisa primero la salud de la cuenta (sección 4). Si está limitada, registra los datos, no des veredictos y avísalo en el reporte.
3. Agrega las filas a la bitácora (más reciente arriba), calcula múltiplo e intención por mil, actualiza el estado de cada gancho en la biblioteca y reescribe la sección 6 «Clasificación actual» (ganchos ordenados por % que pasa de 3 s y múltiplo de vistas, con número de usos y veredicto).
4. Copia el archivo a `~/.claude/instagram/ganchos.md` y súbelo al repo con lo demás.

## 1. Plan de la semana objetivo (agente de marketing)

Lee primero `herramientas/agente/plan.md`: si ahí la semana ya está decidida (por ejemplo, un reel ya producido y listo en el repo), respétalo y no lo vuelvas a hacer.

Hoja del plan: `https://claude.ai/artifact/8AtS9naVAhAYHD1mEKqhsB` (slug `3a115c95-ca38-448d-8782-2cd1f39987be`, nodo `5e7c39ac-aa68`, motor `workbook`, hoja "Calendario"). Columnas: A Fecha · B Día · C Feed · D Hora · E Rama · F Embudo · G Tema y ángulo · H Gancho · I Palabra CTA · J Stories · K Estado. Se lee y edita con las herramientas de Claude Docs (`readCells`, `applyEdits` con `base` = revisión).

- **Hay filas y guion** (`herramientas/semanaN/guion_semanaN.md`): úsalos.
- **Hay filas pero no guion:** escribe el guion completo con el formato de `herramientas/semana2/guion_semana2.md` (todas las slides, texto exacto, visual por slide, caption por post).
- **No hay filas:** el agente de marketing planea la semana primero:
  - **Presupuesto del mes primero:** con `getScheduledPosts` cuenta lo programado de cada mes calendario que toque la semana objetivo, **una vez por cada red** (una pieza con Instagram y TikTok cuenta 2), y con `getAnalyticsDataByMetrics` lo ya publicado en Instagram (IGPO02, IGRE02, stories) y TikTok (TKPO02). Lo que falló no cuenta. El mes nunca pasa de 20. Reparto base mensual: 8 reels en Instagram, 4 de ellos también en TikTok, 6 posts de feed y 2 stories (calendario base en voice.md y plan.md). Si no alcanza, recorta primero stories, luego posts de feed, luego reels de TikTok; nunca reels de Instagram.
  - **Intercala posts y reels:** nunca dos posts seguidos en el feed, contando lo último publicado de la semana anterior; dos reels seguidos solo dos veces al mes. Semanas 1 y 3: sáb 9:00 reel · lun 8:00 post · mar 19:00 reel + TikTok · mié 13:00 story · jue 8:00 post. Semanas 2 y 4: sáb 9:00 reel · lun 8:00 post · mar 19:00 reel + TikTok.
  - Las 4 ramas, una por post.
  - **Un gancho por pieza, según `ganchos.md`:** cada reel y cada post lleva un ID de gancho (H1, H2… para reels; P1, P2… para portadas de posts) al inicio de la columna «Gancho» de la hoja. Respeta la rotación: nadie repite gancho en dos reels seguidos, cada gancho se usa 2 veces antes del veredicto, al menos 2 de los 8 reels del mes prueban ganchos nuevos o variantes, y los ganadores reciben más espacios. El gancho se escribe con la estructura de la biblioteca, adaptado al tema de la semana.
  - Mezcla del embudo según la fase de la fecha (voice.md): Fase 1 hasta 18 dic: 3 TOFU + 1 MOFU en feed y 1 BOFU en stories; Fase 2 (19 dic – 18 ene): 30/50/20; Fase 3 (19 ene – 18 feb): 20/30/50.
  - Posts de feed: carruseles de 5–7 slides o imágenes únicas. Reels: guion completo en español con la estructura de la skill de reels (gancho, problema en 2 o 3 escenas, giro, solución, resultado, cierre), una escena por frase, qué se ve en cada escena, texto para la voz (ElevenLabs, siglas como se pronuncian: «pos», «e erre pe»; números con letra; pausas marcadas con la puntuación: punto para pausa corta y puntos suspensivos para pausa larga; sin signos de exclamación en las consecuencias), **indicación de voz y entrega por frase** (peso emocional, ritmo, pausas y palabras acentuadas, para que las líneas de consecuencia suenen firmes, sobrias y de alto riesgo, no casuales ni planas; ver las indicaciones de cada gancho en ganchos.md y en el reporte de ganchos), texto en pantalla, caption y portada (ver voice.md, "Estratega y creador de reels").
  - Palabra clave CTA (Negocio, Administración, ERP, POS) según la fase.
  - Temas de temporada (fechas, quincena, cuesta de enero, etc.) y lo que contestó la gente en stories si hay datos.
  - Agrega las filas a la hoja con Estado "Por hacer" y escribe el guion.
  - Pasa todos los textos por el criterio de `/ig-human` (sin muletillas de IA, sin rayas largas).
- Actualiza `~/.claude/instagram/plan.md` y cópialo a `herramientas/agente/plan.md`.

## 2. Diseño (diseñador de contenido)

Lanza un subagente diseñador con el guion, voice.md y el kit. Instrucciones fijas:
- Base técnica: `herramientas/semana2/build/` (`build2.py` tiene los ayudantes: cabecera, pie, destellos, anillos, puntos, tarjetas de vidrio; `render_final.py` renderiza con Playwright + chequeos). Copia a `/home/claude/pazos/semanaN/build/` y adapta.
- Paleta solo azul; composición tech; feed en ajedrez (alterna claras y azul profundo, sin repetir fondo en portadas seguidas, considerando la última semana publicada); una plantilla distinta por post, inspirada en pantallas reales de PazOS; mockups solo de funciones reales con etiqueta EJEMPLO; sin etiquetas de sección sobre el titular.
- Chequeos obligatorios: texto renderizado idéntico al guion; posts 1080×1350, stories 1080×1920; márgenes 120px (stories 250/90 y hueco para sticker); letra ≥30px fuera de mockups; contraste ≥4.5:1 (≥3:1 en 32px+); fuentes Manrope y Instrument Serif cargadas.
- Salida: JPG calidad 90 en `/home/claude/pazos/semanaN/final/` con nombres `<dia><dd>_<tema>_NN.jpg` (stories `<dia><dd>_story_<tema>.jpg`) y `revision.png` con todas las miniaturas por post.

**Reels (flat vector con escenarios):** los produce el diseñador siguiendo la skill `reels-flat-vector-pazos` (si no está en la sesión, lee `herramientas/reels/SKILL_reels_flat_vector.md`) y parte de la plantilla `herramientas/reels/r03_inventario/` (copia a `/home/claude/pazos/reels/<dia><dd>_<tema>/`). Mantén ese diseño: escenarios que empatizan, personajes con anatomía completa, objetos en su lugar lógico, tres planos con paralaje, una fuente de luz con sombras, texturas animadas, texto arriba palabra por palabra, letreros tipo píldora, UI de PazOS solo con funciones reales y EJEMPLO, cierre con logo y «Comenta [PALABRA]». Revisa 6 a 9 cuadros clave antes del render completo y 4 cuadros del MP4 final.

**Voz de los reels (ElevenLabs), antes de renderizar:**
1. Necesita el navegador integrado de la app de escritorio de Claude en la computadora de Mauricio (herramientas `mcp__remote-devices__Claude_Browser__*`; carga la skill `built-in-browser`). La cuenta de ElevenLabs ya tiene la sesión iniciada ahí. Nunca escribas contraseñas, códigos ni captchas: si pide iniciar sesión, deja el reel sin voz y avísalo.
2. Abre https://elevenlabs.io/app/speech-synthesis/text-to-speech, elige la voz «Silverio – Mexican Spanish», pega el texto de la voz **en un solo párrafo** (el editor solo lee el primer bloque) y genera.
3. Descarga el audio con el botón «Download» de la generación (búscalo con `find` «download»; el ícono del reproductor a veces no descarga). Llega a `~/Downloads` de la computadora. La tarea del domingo tiene conectada la carpeta `~/Documents/PERSONAL/NEGOCIOS/DEVACTA/VIDEOS Y AUDIOS DE CONTENIDO PAZOS`: busca el MP3 primero ahí y luego en `~/Downloads`; si `device_bash` está disponible, muévelo a esa carpeta. Tráelo con `device_stage_files`. Toca solo los MP3 de ElevenLabs que acabas de generar. Copia también el MP4 final de cada reel a esa carpeta.
4. Si dura más de 35 s: `ffmpeg -i in.mp3 -af "silenceremove=stop_periods=-1:stop_duration=0.32:stop_threshold=-40dB,atempo=1.12" voz.mp3`. Detecta los silencios (`silencedetect=n=-40dB:d=0.25`) y úsalos para los cortes de escena y los textos.
5. Guarda el audio en el repo: `voces/semanaN/<dia><dd>_<tema>.mp3`.
6. **Ningún video se publica sin voz.** Si el navegador o la computadora no responden, o ElevenLabs falla: renderiza el reel igual, súbelo al repo y prográmalo en Metricool como borrador (`draft` true, no se publica ni cuenta para las 20), y dile a Mauricio en el reporte que falta la voz y qué texto generar. Cuando haya voz, se sincroniza, se reemplaza el video y se quita el borrador.

Salida del reel: `<dia><dd>_reel_<tema>.mp4` (H.264, 1080×1920, 30 fps, AAC 192k si lleva voz, `-movflags +faststart`) y `portada_<tema>.jpg` (un cuadro del gancho con el texto completo).

Revisa `revision.png` a simple vista antes de seguir. Si algo no cumple, pide la corrección al diseñador.

## 3. Repositorio

- Copia las piezas a `semanaN-AAAA-MM/<dia><dd>_<tema>/` con `caption.txt` (caption exacto del guion) en cada post de feed y en cada reel (MP4 + portada). Guarda el código de cada reel en `herramientas/reels/<dia><dd>_<tema>/` (sin el video).
- Guarda el código y el guion nuevos en `herramientas/semanaN/`.
- Commit (el mensaje termina con las líneas de atribución que indique la sesión) y push a `main`.
- Verifica que cada URL `https://raw.githubusercontent.com/mauricioeliasri-rgb/pazos-contenido/main/...` responda 200.

## 4. Metricool

Marca "paz.o.s", `blogId` 8097261, zona `America/Mexico_City`.
- Primero `getScheduledPosts` de la semana objetivo: no dupliques lo que ya esté programado.
- Feed (carrusel o imagen única): `instagramData.type` "POST", `autoPublish` true, `text` = caption, `mediaAltText` con la portada descrita.
- **Hashtags:** todo caption (posts, reels y TikTok) termina con exactamente 5 hashtags según la sección «Hashtags» de voice.md: 2 de audiencia, 2 de tema y #PazOS. Si un caption del guion trae otros, corrígelo antes de programar.
- Reels: `type` "REEL", `autoPublish` true, `text` = caption, `showReelOnFeed` true, `videoThumbnailUrl` = portada JPG.
- **Reels que también van a TikTok** (los marcados «+ TikTok» en el plan): una sola publicación con `providers` `[{"network":"instagram"},{"network":"tiktok"}]` (cuenta 2), el mismo video, caption y portada, y `tiktokData` `{"privacyOption":"PUBLIC_TO_EVERYONE","disableComment":false,"disableDuet":false,"disableStitch":false,"commercialContentOwnBrand":true,"commercialContentThirdParty":false,"isAigc":<true si lleva voz de ElevenLabs o clips de IA>,"autoAddMusic":<true solo si el reel no tiene voz>}`. En `tiktokData` también va `"title"` (obligatorio, unas 5 palabras del tema); `autoAddMusic` solo funciona con fotos, así que en videos siempre va false. Todo video lleva pista de audio (si no tiene voz, una pista silenciosa: `ffmpeg -i in.mp4 -f lavfi -i anullsrc=r=44100:cl=stereo -map 0:v -map 1:a -c:v copy -c:a aac -b:a 128k -shortest -movflags +faststart out.mp4`). Música en Instagram: `instagramData.audioConfiguration` con `audioId` numérico (si buscas por nombre y hay varios resultados, Metricool devuelve candidatos: elige un instrumental tranquilo) y `audioVolume` 60 si no hay voz o 15 si hay voz. Si TikTok rechaza algo, programa el reel solo en Instagram y avísalo. Con voz de ElevenLabs, también `instagramData.isAiGenerated` true. Si el reel usa clips hechos con IA, `isAiGenerated` true. Música: si la cuenta está conectada por Facebook, `audioConfiguration.audioId` con un término de búsqueda (tema o canción del catálogo) y `audioVolume` bajo (20–30) para que no tape la voz; si Metricool lo rechaza, programa sin música y avisa.
- Stories: `type` "STORY", sin `text`. `autoPublish` **false** si la story lleva sticker (encuesta, quiz, preguntas, link): llega aviso a la app de Metricool para agregarlo. `true` si no lleva sticker.
- Guarda los `plannerUrl`.

## 5. Cierre

- Hoja: Estado "Listo" en las filas programadas.
- Reporte al usuario (SendUserMessage + SendUserFile con `revision.png`): **primero los ganchos**: lo que se midió esta semana (pieza, gancho, vistas, % que pasa de 3 s, múltiplo), la clasificación actual, qué ganchos se usan la semana que viene y por qué, y si la cuenta está limitada; luego la tabla día · hora · pieza · gancho · rama · embudo · automática o manual; qué stories necesitan el sticker y cuál; cualquier cosa que no se pudo hacer y por qué.
- Si un paso falla (GitHub, Metricool, la hoja), no reintentes a ciegas más de una vez: termina lo demás y repórtalo.
