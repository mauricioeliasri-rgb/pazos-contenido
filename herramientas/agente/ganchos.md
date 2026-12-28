# Pruebas de ganchos · @paz.os_mx

Cada reel y cada post prueba un gancho. Cada domingo el agente de marketing mide en Metricool lo que ya cumplió 7 días, anota los resultados aquí y usa la clasificación para elegir los ganchos de la semana siguiente. Este archivo es la fuente de verdad: se actualiza en cada corrida y se sube al repo.

Origen de los ganchos: reporte «Reporte de ganchos: 6 reels virales y 5 ganchos para PazOS» (https://claude.ai/artifact/8YaBRLWeeKSsjvcaVEBJEQ, 10 dic 2026).

## 1. Biblioteca de ganchos

| ID | Estructura | Gancho base (0–3 s) | Texto en pantalla | Estado |
| --- | --- | --- | --- | --- |
| E1 | Historia en escenas (escena reconocible + giro) | «Diciembre. Tu mejor mes.» | Diciembre. Tu mejor mes. | En prueba (uso 1 medido: reel 03, vie 11 dic 19:00, Instagram + TikTok; 30.5% pasa de 3 s) |
| H1 | Consecuencia de un error común | «Desde que contrataste, la caja ya no cuadra… y no es mala suerte.» | Desde que contrataste, la caja no cuadra | En prueba (uso 1: reel «Desde que contrataste», mar 22 dic 19:00, solo Instagram; preliminar a 5 días: 65.9% pasa de 3 s, 1,474 vistas. Uso 2: mar 5 ene «Desde que tu encargado abre») |
| H2 | Autoprueba en el segundo uno | «Contesta sin abrir nada: ¿cuánto vendió cada sucursal ayer?» | ¿Cuánto vendió cada sucursal ayer? | En prueba (uso 1: sáb 2 ene «¿Cuánto cobró cada quien ayer?», versión equipo) |
| H3 | Objeto de diario con verdad incómoda | «Tu banco te avisa cada peso que sale. Tu negocio, no.» (puente: gastos y estado de resultados) | Tu banco te avisa. Tu negocio, no. | Sin probar |
| H4 | Acertijo con números | «Este mes vendiste doce mil pesos más… y te quedó lo mismo. ¿Dónde está la diferencia?» | Vendes más y te queda lo mismo | Sin probar |
| H5 | Lista tapada que se destapa | «Roba esta lista antes de abrir tu segunda sucursal.» | Antes de abrir tu segunda sucursal | Sin probar |
| H6 | Lista tapada para inversionistas | «Vas a abrir un negocio. Esto tiene que estar en orden antes del primer día.» | Antes de abrir, esto en orden | Sin probar (segmento inversionistas) |

Estructuras de portada ya usadas en posts del feed (línea base):
- **P1 Escena de dolor con número:** «Son las 10 de la noche… y el corte no cuadra. Faltan $350.»
- **P2 Número que te habla:** «Tu negocio te habla con 3 números.»
- **P3 Cuenta regresiva:** «Diciembre empieza en 7 días…»
- **P4 Identidad y humor:** «Todos tenemos un perfil a la hora de cerrar la caja.»
- **P5 Empatía:** «Hay días en que todo llega junto…»
- **P6 Comparativa:** «Libreta, Excel o sistema.»
- **P7 Errores con consecuencia (número + costo futuro):** «3 errores de diciembre que se pagan en enero.»
- **P8 Pasos con promesa:** «Tu corte de caja en 4 pasos, para no contar tres veces.»
- **P9 Pregunta con consecuencia:** «Si faltas una semana, ¿qué pasa?»

Indicaciones de voz y entrega por gancho (detalle en el reporte de ganchos): **H1** firme y sobria, pausa larga antes de «y no es mala suerte», acento en «contrataste» y «no cuadra», tono que cae. **H2** imperativo cercano en «Contesta», «cada sucursal» y «ayer» acentuados, 3 s de silencio en la edición, consecuencia lenta y grave. **H3** contraste: primera mitad neutra, «Tu negocio, no» lento y bajo, «no» seco. **H4** contador que repasa cuentas: «doce mil pesos más» limpio, pausa larga antes de «y te quedó lo mismo», pregunta lenta sin subir al final. **H5** urgente y cómplice, el más rápido, acento en «Roba» y «segunda sucursal», respiro antes de cada renglón. **H6** sereno y seguro, como asesor de inversión: ritmo pausado, acento en «antes del primer día».

Un gancho nuevo entra con el siguiente ID libre (H7, H8…; P8…) y su estructura. Una variante de un gancho ganador conserva la estructura y lleva sufijo (H1b, H1c).

## 2. Cómo se prueba

- **Un gancho por pieza.** En la hoja del plan, la columna «Gancho» empieza con el ID («H2 · ¿Cuánto vendiste ayer?»). El guion lo repite.
- **Rotación.** Cada gancho se usa al menos 2 veces antes de dar veredicto, con temas distintos y en horarios equivalentes (los reels van mar 19:00 o sáb 9:00). Nunca el mismo gancho dos reels seguidos.
- **Explorar y explotar.** De los 8 reels del mes: al menos 2 para ganchos sin probar o variantes nuevas, y el resto para ganadores y ganchos en prueba. Cuando hay ganador, se hacen 2 variantes nuevas de su estructura para el mes siguiente.
- **Todo lo demás igual.** Mismo estilo de reel (flat vector, skill reels-flat-vector-pazos), duración de 25 a 35 s y CTA de palabra clave, para que la diferencia la explique el gancho.

## 3. Qué se mide (Metricool, a los 7 días de publicado)

`getAnalyticsDataByMetrics`, brandId 8097261, rango = fecha de publicación a fecha + 7 días.

**Reels** (conector reels):
- Gancho: **IGRE28** % de vistas que pasaron de 3 s (más alto, mejor) y **IGRE30** % que lo saltó en los primeros 3 s (más bajo, mejor). Son las métricas principales del gancho.
- Alcance: **IGRE23** vistas, **IGRE11** cuentas alcanzadas.
- Retención: **IGRE27** % promedio visto, **IGRE24** tiempo promedio.
- Intención: **IGRE21** compartidos, **IGRE12** guardados, **IGRE07** comentarios, **IGRE29** reposts.
- Para identificar el reel: **IGRE02** fecha y hora, **IGRE06** URL, **IGRE03** texto.
- Un reel que también salió en TikTok lleva dos filas en la bitácora, una por red. El veredicto de un gancho se decide con Instagram; TikTok confirma o contradice y se anota en la clasificación.

**TikTok** (red tiktok, conector posts): **TKPO07** vistas, **TKPO11** alcance, **TKPO15** tiempo promedio visto y **TKPO13** % que lo ve completo (TikTok no da el dato de los primeros 3 s: estas dos son su señal de gancho), **TKPO16** % de vistas que vienen de «Para ti», **TKPO10** compartidos, **TKPO23** guardados, **TKPO09** comentarios; **TKPO02** fecha, **TKPO03** URL, **TKPO05** descripción. El múltiplo de TikTok se calcula solo contra videos de TikTok.

**Posts del feed** (conector posts): **IGPO28** vistas, **IGPO14** alcance, **IGPO15** guardados, **IGPO27** compartidos, **IGPO08** comentarios, **IGPO29** seguidores ganados, **IGPO13** likes; **IGPO02** fecha, **IGPO06** URL, **IGPO03** texto.

**Cálculos:**
- **Múltiplo de vistas** = vistas ÷ mediana de vistas de las últimas 8 piezas del mismo formato (reels contra reels, posts contra posts).
- **Intención por mil** = (compartidos + guardados + comentarios) ÷ vistas × 1,000.
- **Comentarios con palabra clave y DMs:** Metricool no los separa; se anotan si Mauricio los reporta, o se dejan en blanco.

## 4. Veredicto

Después de 2 usos (máximo 3):
- **Ganador:** % que pasa de 3 s al menos 5 puntos arriba del promedio de los reels de la cuenta **y** múltiplo de vistas de 1.3 o más en promedio. Recibe más espacios y variantes.
- **Descartado:** % que pasa de 3 s 5 puntos o más abajo del promedio **y** múltiplo menor a 0.8 en sus dos usos. Sale de la rotación.
- **Sigue en prueba:** todo lo demás; un tercer uso decide.
- Con menos de 4 reels medidos en la cuenta no hay promedio confiable: se anota todo y no se da veredicto.

**Salud de la cuenta primero.** Si la mediana de alcance de las últimas 5 publicaciones cae por debajo del 30% de la mediana de las 10 anteriores, la cuenta está limitada: se registran los datos pero esa semana no hay veredictos, y se avisa a Mauricio en el reporte.

## 5. Bitácora de resultados

Más reciente arriba. Una fila por pieza medida a los 7 días.

| Publicada | Pieza | Formato (red) | Gancho (y hashtags de tema) | Vistas | Alcance | Pasa 3 s | Salta 3 s | Retención | Compartidos | Guardados | Comentarios | Seguidores | Múltiplo | Nota |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-12-17 | [Si faltas una semana, ¿qué pasa?](https://www.instagram.com/p/DhDWu2JG2Ne/) | Carrusel | P9 · #dueñodenegocio | 189 | 144 | – | – | – | 1 | 0 | 0 | 0 | 9.69 | Medido el 27 dic. Múltiplo inflado: la mediana de los 8 posts previos es 19.5 (casi todos con poco alcance). Contra la línea base de 377: 0.50. Intención por mil: 5.3 |
| 2026-12-15 | [Tu corte de caja en 4 pasos](https://www.instagram.com/p/Dg-M6Ywm5ND/) | Carrusel | P8 · #puntodeventa | 16 | 5 | – | – | – | 0 | 0 | 0 | 0 | 0.17 | Medido el 27 dic. Mediana previa 96. Contra 377: 0.04. Se quedó en el grupo de 3 a 7 cuentas alcanzadas |
| 2026-12-14 | [Pagaste a todos. ¿Y a ti?](https://www.instagram.com/p/Dg7n8IiG0hk/) | Imagen | P5 · #emprendermexico | 15 | 7 | – | – | – | 0 | 0 | 0 | 0 | 0.16 | Medido el 27 dic. Mediana previa 96. Contra 377: 0.04. Grupo de poco alcance |
| 2026-12-12 | [Diccionario del dueño en diciembre](https://www.instagram.com/p/Dg2lotxG_2A/) | Carrusel | P4 · #dueñodenegocio | 178 | 142 | – | – | – | 1 | 0 | 0 | 0 | 1.86 | Medido el 20 dic. Múltiplo inflado: la mediana de los 8 posts previos (95.5) incluye posts con la cuenta limitada. Contra la línea base de 377: 0.47. Intención por mil: 5.6 |
| 2026-12-11 | [Inventario a ojo (reel 03)](https://www.instagram.com/reel/Dg1E_VPvyih/) | Reel (Instagram) | E1 · #controldeinventario #inventario | 254 | 218 | 30.2% | 69.8% | 5.3 s promedio (% sin dato) | 1 | 0 | 2 | – | – | Medido el 20 dic. Primer reel: sin mediana para comparar. 252 vistas a las 44 h y 254 al medir: dejó de repartirse. Intención por mil: 11.8. 1 repost |
| 2026-12-11 | [Inventario a ojo (reel 03)](https://www.tiktok.com/@pazos.mx/video/7718216844544347410) | Video (TikTok) | E1 · #controldeinventario #inventario | 89 | sin dato | – | – | sin dato | 0 | sin dato | 0 | – | – | Medido el 20 dic. Primer video. Metricool no entrega tiempo promedio, % completo ni alcance. Mismas 89 vistas que el 13 dic |
| 2026-12-10 | [3 errores de diciembre que se pagan en enero](https://www.instagram.com/p/DgxVAhRlYXa/) | Carrusel | P7 · #cuestadeenero | 169 | 120 | – | – | – | 1 | 0 | 0 | 0 | 1.30 | Medido el 20 dic. Múltiplo inflado (mediana previa 130, con posts limitados). Contra 377: 0.45. Intención por mil: 5.9 |
| 2026-12-08 | [Libreta, Excel o sistema](https://www.instagram.com/p/DgsLKEhDUqo/) | Carrusel | P6 | 5 | 2 | – | – | – | – | 0 | 0 | 0 | – | Cuenta limitada (aviso de Instagram del 7 dic). Remedido a 7 días el 13 dic: sin cambios |
| 2026-12-07 | [La semana de un dueño en diciembre](https://www.instagram.com/p/DgpmiI_Clyb/) | Carrusel | P5 | 12 | 4 | – | – | – | – | 0 | 0 | 0 | – | Cuenta limitada. Remedido a 7 días el 13 dic: sin cambios |
| 2026-12-05 | [Bingo del dueño](https://www.instagram.com/p/Dgkj8JBiIFr/) | Imagen | P4 | 22 | 3 | – | – | – | – | 0 | 0 | 0 | – | Cuenta limitada. Remedido a 7 días el 13 dic: sin cambios |
| 2026-12-01 | [Cierra el año en orden](https://www.instagram.com/p/DgaJ9v-iLry/) | Carrusel | P3 | 237 | 193 | – | – | – | 1 | 0 | 0 | 0 | 0.63 | |
| 2026-11-30 | [Sabemos lo que es administrar los gastos](https://www.instagram.com/p/DgXlEUbiO19/) | Imagen | P5 | 323 | 258 | – | – | – | 1 | 0 | 0 | 1 | 0.86 | |
| 2026-11-28 | [¿Qué tipo de dueño eres?](https://www.instagram.com/p/DgSic3uCoEP/) | Carrusel | P4 | 20 | 6 | – | – | – | – | 0 | 0 | 0 | 0.05 | |
| 2026-11-24 | [Diciembre empieza en 7 días](https://www.instagram.com/p/DgIIXHoiKuG/) | Carrusel | P3 | 436 | 347 | – | – | – | 1 | 1 | 0 | 0 | 1.16 | |
| 2026-11-23 | [El corte no cuadra](https://www.instagram.com/p/DgFjlApiFHb/) | Carrusel | P1 | 433 | 313 | – | – | – | 1 | 0 | 0 | 0 | 1.15 | |
| 2026-11-21 | [Tu negocio te habla con 3 números](https://www.instagram.com/p/DgAhI0viBTI/) | Carrusel | P2 | 430 | 314 | – | – | – | 1 | 0 | 0 | 0 | 1.14 | |

Línea base (posts del 21 nov al 1 dic, antes de la limitación): mediana de 377 vistas (el múltiplo de esas filas se calcula contra ese número). Las portadas con escena de dolor o número concreto (P1, P2 y P3 del 24 nov) quedaron 14–16% arriba; la de identidad y humor (P4) quedó en 20 vistas. Datos tomados el 10 dic 2026; las filas con menos de 7 días se vuelven a medir el domingo.

## 6. Clasificación actual

Actualizada el 27 dic 2026. **Cuenta ya no limitada** (ver salud abajo). Todavía no hay veredictos: hay 1 reel medido a 7 días y 1 preliminar, y se necesitan 4 para tener un promedio confiable.

**Reels de Instagram (orden por % que pasa de 3 s):**

| Lugar | Gancho | Usos medidos | Pasa 3 s | Vistas | Múltiplo | Veredicto |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | H1 Consecuencia de un error común | 1 (preliminar a 5 días; se cierra el 3 ene) | 65.9% | 1,474 | 5.76 contra el único reel previo | En prueba, señal muy fuerte |
| 2 | E1 Historia en escenas | 1 | 30.5% | 256 | – | En prueba |
| – | H2 (sale sáb 2 ene), H3, H4, H5, H6 | 0 | – | – | – | Sin probar |

H1 preliminar (reel del 22 dic, medido el 27 dic a unos 5 días): 1,474 vistas, 1,303 cuentas alcanzadas, 65.9% pasa de 3 s (34.1% lo salta), 15.3 s de tiempo promedio (de 34.8 s), 1 compartido, 2 guardados, 0 comentarios. Intención por mil: 2.0. Más del doble de % que pasa de 3 s que E1 y casi 6 veces sus vistas. Con 2 reels no hay promedio, así que no es veredicto; sí confirma que H1 se queda en su segundo uso del mar 5 ene.

TikTok: E1 con 90 vistas; no alcanza para confirmar ni contradecir. H1 no salió en TikTok.

**Posts del feed (sin veredicto; vistas por uso):** P1 434 · P2 432 · P3 437 y 238 · P5 324, 13* y 15 · P9 189 · P7 169 · P4 20, 23* y 178 · P6 8* · P8 16. El asterisco marca los publicados del 5 al 8 dic, con la cuenta limitada.

**Salud de la cuenta (27 dic): no limitada.** Mediana de alcance de las últimas 5 publicaciones = 142 (reel 22 dic 1,303, post 17 dic 144, post 15 dic 5, post 14 dic 7, post 12 dic 142). Mediana de las 10 anteriores = 156.5 (23 nov al 11 dic). 142 es el 91%, arriba del límite de 30%.
- Sigue habiendo dos grupos: publicaciones que alcanzan 120 a 1,303 cuentas y publicaciones que se quedan en 4 a 7 (28 nov, 5, 7, 8, 14 y 15 dic). Las del grupo bajo son carruseles e imágenes con ganchos distintos (P4, P5, P6, P8), así que no se le puede atribuir al gancho. Tampoco sigue un día fijo: hay lunes, martes y sábados en los dos grupos.

**Se mide el 3 ene:** reel del 22 dic (H1) a 7 días. **El 10 ene:** reel del sáb 2 ene (H2), post del lun 4 ene (P1).

**Ganchos de la semana del 2 al 8 ene:** sáb 2 **H2** (primer uso, versión equipo: «Contesta sin abrir nada: ¿cuánto cobró cada quien ayer?») · mar 5 **H1** (segundo uso, la mejor señal hasta hoy: «Desde que tu encargado abre, ya no sabes qué pasa… y no es falta de confianza») · posts lun 4 **P1** (escena con número, de lo mejor en la línea base) y jue 7 **P6** (comparativa, a probar con la cuenta sana). Siguen: sáb 9 **H3** · mar 12 **H4** · sáb 16 **H5** (o H1b). Si H1 cierra a 7 días arriba de 50% y H2 queda abajo, se propone una variante H1b para la segunda ronda.
