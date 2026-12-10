# /content · Producción y programación semanal de @paz.os_mx

Se corre **cada domingo**. Produce y programa la **semana objetivo**: del sábado siguiente (domingo + 6 días) al viernes (domingo + 12 días). Ejemplo: domingo 29 nov → semana del sáb 5 al vie 11 dic.

Roles:
- **Agente de marketing:** dueño del plan (hoja de Sheets + guion). Sigue `agente/voice.md`: estrategia de 3 fases, 4 ramas (Miedo, Empatía, Educación, Entretenimiento) y embudo (TOFU, MOFU, BOFU).
- **Diseñador de contenido:** crea las piezas con el kit de marca y las programa.

Reglas que nunca cambian: **todo en español de México** (guiones, texto en pantalla, voz, captions y textos alternativos), aunque las instrucciones lleguen en inglés; máximo 20 publicaciones al mes en Metricool (todo cuenta: reels, posts y stories); cada semana lleva reels y posts intercalados; reels animados en flat vector con escenarios (skill `reels-flat-vector-pazos`, copia en `herramientas/reels/SKILL_reels_flat_vector.md`), sin nadie a cámara; nunca inventar resultados, clientes ni testimonios; solo funciones reales de PazOS; datos con fuente verificable; tono de aliado, de tú; sin rayas largas (—) en los textos que se publican.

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

## 1. Plan de la semana objetivo (agente de marketing)

Lee primero `herramientas/agente/plan.md`: si ahí la semana ya está decidida (por ejemplo, un reel ya producido y listo en el repo), respétalo y no lo vuelvas a hacer.

Hoja del plan: `https://claude.ai/artifact/8AtS9naVAhAYHD1mEKqhsB` (slug `3a115c95-ca38-448d-8782-2cd1f39987be`, nodo `5e7c39ac-aa68`, motor `workbook`, hoja "Calendario"). Columnas: A Fecha · B Día · C Feed · D Hora · E Rama · F Embudo · G Tema y ángulo · H Gancho · I Palabra CTA · J Stories · K Estado. Se lee y edita con las herramientas de Claude Docs (`readCells`, `applyEdits` con `base` = revisión).

- **Hay filas y guion** (`herramientas/semanaN/guion_semanaN.md`): úsalos.
- **Hay filas pero no guion:** escribe el guion completo con el formato de `herramientas/semana2/guion_semana2.md` (todas las slides, texto exacto, visual por slide, caption por post).
- **No hay filas:** el agente de marketing planea la semana primero:
  - **Presupuesto del mes primero:** con `getScheduledPosts` cuenta todo lo programado o publicado en cada mes calendario que toque la semana objetivo. El mes nunca pasa de 20. Reparto base mensual: 8 reels, 8 posts de feed y 4 stories (unas 2 + 2 + 1 por semana). Si no alcanza, recorta primero stories, luego posts de feed, al final reels.
  - **Intercala posts y reels:** nunca dos reels ni dos posts seguidos en el feed, contando lo último publicado de la semana anterior. Semana tipo: lun 8:00 post · mar 19:00 reel · mié 13:00 story · jue 8:00 post · sáb 9:00 reel. Si el presupuesto obliga a quitar algo, quita en pares (un post y un reel) o la story, para no romper el intercalado.
  - Las 4 ramas, una por post.
  - Mezcla del embudo según la fase de la fecha (voice.md): Fase 1 hasta 18 dic: 3 TOFU + 1 MOFU en feed y 1 BOFU en stories; Fase 2 (19 dic – 18 ene): 30/50/20; Fase 3 (19 ene – 18 feb): 20/30/50.
  - Posts de feed: carruseles de 5–7 slides o imágenes únicas. Reels: guion completo en español con la estructura de la skill de reels (gancho, problema en 2 o 3 escenas, giro, solución, resultado, cierre), una escena por frase, qué se ve en cada escena, texto para la voz (ElevenLabs, siglas como se pronuncian: «pos», «e erre pe»; números con letra), texto en pantalla, caption y portada (ver voice.md, "Estratega y creador de reels").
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
3. Descarga el audio (botón de descarga de la generación). Llega a `~/Downloads` de la computadora; tráelo con `device_stage_files` (aparece en `/mnt/user-data/uploads/Downloads/`). Toca solo los MP3 de ElevenLabs que acabas de generar.
4. Si dura más de 35 s: `ffmpeg -i in.mp3 -af "silenceremove=stop_periods=-1:stop_duration=0.32:stop_threshold=-40dB,atempo=1.12" voz.mp3`. Detecta los silencios (`silencedetect=n=-40dB:d=0.25`) y úsalos para los cortes de escena y los textos.
5. Guarda el audio en el repo: `voces/semanaN/<dia><dd>_<tema>.mp3`.
6. Si el navegador o la computadora no responden, o ElevenLabs falla: el reel sale en su versión sin voz (texto en pantalla con tiempo de lectura: palabras ÷ 3 + 0.8 s por frase, música en Metricool) y lo dices en el reporte.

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
- Reels: `type` "REEL", `autoPublish` true, `text` = caption, `showReelOnFeed` true, `videoThumbnailUrl` = portada JPG. Si el reel usa clips hechos con IA, `isAiGenerated` true. Música: si la cuenta está conectada por Facebook, `audioConfiguration.audioId` con un término de búsqueda (tema o canción del catálogo) y `audioVolume` bajo (20–30) para que no tape la voz; si Metricool lo rechaza, programa sin música y avisa.
- Stories: `type` "STORY", sin `text`. `autoPublish` **false** si la story lleva sticker (encuesta, quiz, preguntas, link): llega aviso a la app de Metricool para agregarlo. `true` si no lleva sticker.
- Guarda los `plannerUrl`.

## 5. Cierre

- Hoja: Estado "Listo" en las filas programadas.
- Reporte al usuario (SendUserMessage + SendUserFile con `revision.png`): tabla día · hora · pieza · rama · embudo · automática o manual; qué stories necesitan el sticker y cuál; cualquier cosa que no se pudo hacer y por qué.
- Si un paso falla (GitHub, Metricool, la hoja), no reintentes a ciegas más de una vez: termina lo demás y repórtalo.
