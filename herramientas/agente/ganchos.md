# Pruebas de ganchos · @paz.os_mx

Cada reel y cada post prueba un gancho. Cada domingo el agente de marketing mide en Metricool lo que ya cumplió 7 días, anota los resultados aquí y usa la clasificación para elegir los ganchos de la semana siguiente. Este archivo es la fuente de verdad: se actualiza en cada corrida y se sube al repo.

Origen de los ganchos: reporte «Reporte de ganchos: 6 reels virales y 5 ganchos para PazOS» (https://claude.ai/artifact/8YaBRLWeeKSsjvcaVEBJEQ, 10 dic 2026).

## 1. Biblioteca de ganchos

| ID | Estructura | Gancho base (0–3 s) | Texto en pantalla | Estado |
| --- | --- | --- | --- | --- |
| E1 | Historia en escenas (escena reconocible + giro) | «Diciembre. Tu mejor mes.» | Diciembre. Tu mejor mes. | En prueba (reel 03, vie 11 dic 19:00, Instagram + TikTok) |
| H1 | Consecuencia de un error común | «Desde que contrataste, la caja ya no cuadra… y no es mala suerte.» | Desde que contrataste, la caja no cuadra | En prueba (uso 1: reel «Desde que contrataste», mar 22 dic 19:00, solo Instagram; producido el 13 dic, falta unir la voz y programar) |
| H2 | Autoprueba en el segundo uno | «Contesta sin abrir nada: ¿cuánto vendió cada sucursal ayer?» | ¿Cuánto vendió cada sucursal ayer? | Sin probar |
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

Indicaciones de voz y entrega por gancho (detalle en el reporte de ganchos): **H1** firme y sobria, pausa larga antes de «y no es mala suerte», acento en «contrataste» y «no cuadra», tono que cae. **H2** imperativo cercano en «Contesta», «cada sucursal» y «ayer» acentuados, 3 s de silencio en la edición, consecuencia lenta y grave. **H3** contraste: primera mitad neutra, «Tu negocio, no» lento y bajo, «no» seco. **H4** contador que repasa cuentas: «doce mil pesos más» limpio, pausa larga antes de «y te quedó lo mismo», pregunta lenta sin subir al final. **H5** urgente y cómplice, el más rápido, acento en «Roba» y «segunda sucursal», respiro antes de cada renglón. **H6** sereno y seguro, como asesor de inversión: ritmo pausado, acento en «antes del primer día».

Un gancho nuevo entra con el siguiente ID libre (H6, H7…; P7…) y su estructura. Una variante de un gancho ganador conserva la estructura y lleva sufijo (H1b, H1c).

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

Actualizada el 13 dic 2026. Todavía no hay ningún reel con 7 días cumplidos, así que no hay clasificación ni veredictos de reels.

**Dato preliminar (no cuenta para veredicto):** E1, reel 03 «Inventario a ojo», publicado el vie 11 dic a las 19:03, medido el 13 dic con unas 44 horas:
- Instagram: 252 vistas, 218 cuentas alcanzadas, 30% pasa de 3 s, 70% lo salta en los primeros 3 s, tiempo promedio 5.3 s, 1 compartido, 0 guardados, 2 comentarios, 1 repost. Hashtags de tema: #controldeinventario #inventario.
- TikTok: 89 vistas, 0 compartidos, 0 comentarios (tiempo promedio y % completo todavía sin dato).
- Se mide a 7 días el domingo 20 dic y entra a la bitácora.

**Salud de la cuenta (13 dic):** mediana de alcance de las últimas 5 publicaciones = 120 (reel 11 dic 218, post 12 dic 121, post 10 dic 120, post 8 dic 2, post 7 dic 4); mediana de las 8 anteriores disponibles = 225.5. 120 es el 53%, arriba del 30%: según la regla, la cuenta ya no está limitada. Los posts del 10 y 12 dic (168 y 149 vistas) siguen abajo de la línea base de 377.

**Posts del feed (línea base, sin veredicto formal):** P1, P2 y P3 (escena de dolor, número, cuenta regresiva) siguen arriba de la mediana; P4 (identidad y humor) abajo en sus dos usos (20 y 22 vistas, el segundo con la cuenta limitada).

**Ganchos de la semana del 19 al 25 dic:** solo hay espacio para 1 pieza (diciembre llega a 20). Va **H1** en el reel del mar 22: es la primera prueba de un gancho de crecimiento (primer empleado), no repite el gancho del reel anterior (E1) y adelanta la rotación de enero. Para no repetir gancho en dos reels seguidos, enero cambia a: sáb 2 H2 · mar 5 H1 (segundo uso) · sáb 9 H3 · mar 12 H4 · sáb 16 H5 (o H1b).
