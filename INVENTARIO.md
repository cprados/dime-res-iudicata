# Dime: inventario completo del remaster

Qué es la canción, de dónde salió cada pista y todo lo que se hizo para mezclarla. Describe la mezcla definitiva, `03_Proyectos_Reaper/Dime.rpp`, que es la que suena en `04_Canciones/Dime.wav` y `Dime.mp3`.

Trabajo hecho del 20 al 24 de diciembre de 2026. Los ajustes están leídos del propio proyecto; cuando un dato sale solo de las notas de trabajo, se indica.

1. [La canción](#1-la-canción)
2. [El material de partida](#2-el-material-de-partida)
3. [Cómo se obtuvo cada pista](#3-cómo-se-obtuvo-cada-pista)
4. [Correcciones musicales](#4-correcciones-musicales)
5. [La mezcla, pista a pista](#5-la-mezcla-pista-a-pista)
6. [Máster](#6-máster)
7. [Exportación, etiquetas y portada](#7-exportación-etiquetas-y-portada)
8. [Medidas](#8-medidas)
9. [Todo lo que se probó](#9-todo-lo-que-se-probó)
10. [Cómo rehacerlo](#10-cómo-rehacerlo)

---

## 1. La canción

| | |
|---|---|
| **Título** | Dime |
| **Grupo** | Res Iudicata |
| **Grabación** | Noviembre de 1996, a lo largo de varios días. No se conservan las fechas de inicio y fin |
| **Lugar** | La Factoría de Músicos, calle Luis Peidró, Madrid |
| **Sala** | El local de ensayo del propio grupo, el número 59 |
| **Equipo** | Multipistas digital. Las pistas originales se perdieron y solo quedan mezclas estéreo |
| **Maqueta** | «Maqueta La Factoría-59 1996-11», pista 9, género Pop/Funk (según las etiquetas del MP3 antiguo) |
| **Compás, tono y tempo** | 12/8, Do menor, unas 126 negras con puntillo por minuto |

**El lugar.** La Factoría de Músicos alquilaba locales de ensayo y estudios de grabación. [Cinco Días](https://cincodias.elpais.com/directorio-empresas/empresa/237924/la-factoria-de-musicos) la sitúa en el número 6 de la calle Luis Peidró, 28007 Madrid. [El País](https://elpais.com/diario/1994/04/19/madrid/766754689_850215.html) publicó en abril de 1994 un reportaje, «Fábrica de músicos», sobre los locales de ensayo en naves industriales.

**Los instrumentos**
- **Voz principal** y algunos **coros**, sobre todo en los estribillos.
- **Teclado:** un solo instrumento, con un sonido hecho por capas: una especie de marimba (o campanitas) a partir de un piano, y sintetizadores ambientales. Llevó horas dar con esa mezcla. La intro usa un sonido hasta el segundo 30 aproximadamente y el resto de la canción usa otro.
- **Guitarra.**
- **Bajo** de cinco cuerdas.
- **Batería**, con un charles en «falso 4x4»: larga y corta, sobre la primera y la tercera corchea de cada grupo de tres.

**La forma** (tiempos sobre la grabación del CD)

| Parte | Minuto |
|---|---|
| Intro: voz y teclado | 0:00 a 0:30 |
| Entra la banda, primera estrofa | 0:30 |
| Primer estribillo | 1:02 a 1:16 |
| Enlace y segunda estrofa | 1:16 a 1:48 |
| Segundo estribillo | 1:48 a 2:17 |
| Parte rara | 2:25 a 2:40 |
| Tercer estribillo | 2:55 a 3:26 |
| Parte rara y final | 3:26 a 4:38 |

La letra y los acordes, en un documento de 2008, están en `01_Originales/Dime_letra_y_acordes.doc`.

---

## 2. El material de partida

| Archivo (`01_Originales`) | Qué es |
|---|---|
| `Dime_CD.wav` | **La fuente principal.** Pista 9 de un CD con las maquetas, extraída con VLC sin compresión. 16 bits, 44,1 kHz, 4:37,9 |
| `Dime_MP3.mp3` | MP3 antiguo a 128 kbps, sin nada por encima de 16 kHz. Fue el punto de partida antes de encontrar el CD |

**Diferencias que condicionaron el trabajo**
- El MP3 viene de una copia en cinta: va un **1,6 % más rápido**, suena un **cuarto de semitono más agudo** y su velocidad fluctúa. No basta un factor fijo para ponerlo a la par del CD.
- El CD recorta: sus picos pasan de 0 dB (+0,1 dBTP).
- En el CD todas las voces están unos **4 dB a la izquierda**.

---

## 3. Cómo se obtuvo cada pista

Las separaciones se hicieron en este ordenador con **Ultimate Vocal Remover 6** (UVR, gratuito), sin tarjeta gráfica y con salida **WAV de 32 bits flotante**, porque a 16 bits algunas pistas recortaban hasta 0,9 dB. La batería y la intro salen de **mvsep.com**, cuya versión gratuita partió del MP3 y solo entrega MP3.

### Resumen

| Pista de la mezcla | Archivo (`02_Pistas_separadas`) | Origen | Herramienta |
|---|---|---|---|
| Voz | `Voz.wav` | CD | BS-Roformer, quitar reverb y afinar coros |
| Intro | `Intro_teclado.wav` | MP3 | mvsep, alineado con el CD y con más brillo |
| Marimba | `Marimba.wav` | CD | xlance MSR Keys |
| Guitarra | `Guitarra.wav` | CD | Demucs v4, htdemucs_6s |
| Bajo | `Bajo.wav` | CD | Demucs v4, htdemucs_6s, y nueve notas corregidas |
| Batería | `Bateria.wav` | MP3 | mvsep, alineada con el CD |

### Voz
1. **Separar la voz del CD:** UVR, modelo `bs_roformer_voc_hyperacev2` (unos 41 minutos). Resultado: `Material_de_apoyo/Voz_con_reverb.wav`.
2. **Quitar la reverb y el eco originales:** UVR, método VR, modelo `UVR-DeEcho-DeReverb` (unos 4,5 minutos). El resultado es la base de `Voz.wav`.
3. **Afinar los coros** de los tres estribillos y, aparte, el de 2:12 ([sección 4](#4-correcciones-musicales)). Cada corrección cambia el mismo `Voz.wav`.

### Bajo y guitarra
- UVR, método Demucs, modelo `v4 | htdemucs_6s`, desde el CD. Resultado: `Bajo.wav` y `Guitarra.wav`.
- La pista de bajo se queda muda desde 4:22 (262,35 s). Las últimas notas del bajo están dentro de la pista de guitarra. Se probó a empalmarlas y se decidió dejar que el bajo se diluya en la guitarra.
- Después se corrigieron nueve notas del bajo ([sección 4](#4-correcciones-musicales)), sobre el mismo `Bajo.wav`. La pista sin corregir no se conserva en el historial; se obtiene repitiendo la separación.

### Marimba
- UVR, modelo `xlance MSR Keys` (`xlance_key_mss.ckpt`, unos 35 minutos), desde el CD. Reúne todos los teclados en una pista.
- Antes del segundo 31 no saca casi nada, y por eso la intro tiene una pista propia.

### Batería
La batería separada del CD llevaba pegado un eco de la caja que no se pudo quitar con nada. La de mvsep, hecha desde el MP3, no lo tenía de forma molesta.

1. **Punto de partida:** `Material_de_apoyo/mvsep_bateria.mp3`.
2. **Medir el desfase con el CD:** se compararon los ataques de las dos baterías en ventanas de 4 segundos, cada segundo, de 0:29 a 4:32 (`bateria_medir_desfase.py`).
3. **Estirarla con un mapa variable:** se descartaron los puntos dudosos, se suavizó la curva a 3 segundos y se recolocó el audio con sobremuestreo 4x (`bateria_alinear.py`). Empieza con un fundido de 0,3 s en 28,3 s.
4. **Comprobarlo:** el 90 % de los tramos queda a menos de 6 ms del CD, con un máximo de 26 ms (`bateria_comprobar.py`).

El estiramiento cambia velocidad y tono a la vez, así que también corrige el cuarto de semitono.

### Intro
El teclado de la intro sacado del CD distorsionaba. Se rehízo desde mvsep (`intro_alinear.py` e `intro_montar.py`):

1. **Alinear:** en la intro no hay batería, así que se midió con el teclado. Hubo que corregir hasta 100 ms sobre el mapa de la batería.
2. **Hasta 29,2 s:** la pista `mvsep_instrumental.mp3` entera.
3. **De 29,2 a 35 s:** solo los sintetizadores (`mvsep_piano.mp3` y `mvsep_otros.mp3`), que se desvanecen mientras entra la banda.
4. **Recuperar brillo:** campana de +3 dB en 3,5 kHz (Q 0,8) y estante de +5 dB desde 6 kHz.

---

## 4. Correcciones musicales

### Coros de los estribillos
Los coros sostienen un **Re** sobre el acorde de Sol en «aunque no estés» y «aquí estaré», y salía **entre 20 y 80 centésimas de semitono alto**.

1. **Aislar la voz principal:** UVR con el modelo `karaoke_bs_roformer_anvuew`. Con la voz sola no distinguía voz y coros; funcionó pasándole **la mezcla completa del CD con los dos canales igualados**.
2. **Bajar solo el Re del coro**, armónico a armónico, sin tocar la voz principal ni la duración. Son 17 notas, que quedaron a menos de 15 centésimas de su sitio (`coros_afinar_y_acortar.py`).

| Estribillo | Notas corregidas (inicio) |
|---|---|
| Primero | 1:01,5 · 1:03,4 · 1:09,1 · 1:11,1 |
| Segundo | 1:47,6 · 1:49,5 · 1:55,2 · 1:57,1 · 2:02,8 · 2:04,9 · 2:10,5 |
| Tercero | 3:03,7 · 3:05,5 · 3:11,4 · 3:13,3 · 3:19,0 · 3:20,9 |

3. **Coro de 2:12,4 a 2:13,1:** iba unas 64 centésimas alto y quedó en unas 5. Ahí la separación mezclaba coro y voz principal, así que se corrigió directamente, protegiendo los armónicos de la voz principal (`coros_afinar_2m12.py`).

### Bajo
Se transcribió la línea entera, **485 notas**, y se comparó con los acordes y con lo que tocan guitarra y teclado. Casi todo encajaba; se corrigieron nueve (`bajo_corregir.py`).

| Minuto | Corrección | Motivo |
|---|---|---|
| 2:37,7 · 2:39,1 · 3:38,7 · 3:53,9 · 4:08,9 | La sube a La sostenido | El acorde es Si con séptima mayor, aunque el documento diga B7 |
| 2:51,0 | Do, a su afinación | Medio semitono bajo |
| 3:09,8 | Si bemol, a su afinación | Un poco bajo |
| 3:32,8 · 3:46,1 | Fa, a su afinación | Más de medio semitono bajo |

No se tocaron las notas de paso ni los deslizamientos.

---

## 5. La mezcla, pista a pista

**Proyecto:** Reaper 7.86, 44,1 kHz, 12/8. El tempo sigue a la batería compás a compás con 125 puntos, porque el pulso de la grabación varía ligeramente. Reaper cuenta en negras, así que muestra 190,88, que equivale a unas 127 negras con puntillo.

**Marcadores:** Intro (0:00), Entra la banda (0:30,2) y «Final: el bajo sigue en la guitarra» (4:22,35).

### Volumen, posición y efectos

| N.º | Pista | Volumen | Posición | Envío a Reverb | Efectos, en orden |
|---|---|---|---|---|---|
| 1 | Voz | −5,8 dB | Centro, mono | −10,5 dB | Nova, Kotelnikov |
| 2 | Intro | −3,0 dB | Centro | | rbj4eq |
| 3 | Teclado (marimba) | −11,2 dB | 40 % derecha | −15 dB | Nova, rbj4eq, volume, Saturation |
| 4 | Guitarra | −7,8 dB | 30 % izquierda | −18 dB | Nova |
| 5 | Bajo | −7,8 dB | Centro | | Gateway, Nova |
| 6 | BATERÍA (carpeta) | 0 dB | Centro | | |
| 7 | Batería (del MP3) | −1,8 dB | Centro | | Nova |
| 8 | Caja nueva (Sitala) | −6 dB | Centro | | **En mute**, sin uso |
| 9 | Bombo nuevo (Sitala) | −6 dB | Centro | | **En mute**, sin uso |
| 10 | Referencia: CD original | | | | **En mute**, para comparar |
| 11 | Reverb | 0 dB | Centro | | hpflpf, Supermassive |
| 12 | Guitarra (apertura derecha) | −8,8 dB | 90 % derecha | | Nova |
| 13 | Voz (apertura izquierda) | −19,8 dB | 100 % izquierda | | Nova, Kotelnikov |
| 14 | Voz (apertura derecha) | −19,8 dB | 100 % derecha | | Nova, Kotelnikov |
| 15 | Marimba (eco y color) | −14,9 dB | 15 % izquierda | −10 dB | hpflpf, Nova, rbj4eq, chorus_stereo, delay_pong |
| 16 | Voz intro (cuerpo) | −11,8 dB | Centro, mono | −7 dB | Nova, Kotelnikov, rbj4eq, 1175, Saturation |

Los envíos salen después del fader. Los clips de la banda empiezan en 0:29, con entrada de 30 ms y salida de 0,5 s.

**Los efectos.** Plugins gratuitos: **TDR Nova** (ecualizador), **TDR Kotelnikov** (compresor), **Gateway** (amplificador de bajo), **Valhalla Supermassive** (reverb), **LoudMax** (limitador) y **Youlean Loudness Meter 2** (medidor). Incluidos en Reaper: `rbj4eq`, `hpflpf`, `1175`, `chorus_stereo`, `delay_pong`, `Saturation` y `volume`. Todos están activos.

En `rbj4eq`, todas las bandas son campanas de Q 0,8. Las frecuencias de este documento son las que aplica el código del efecto; el nombre que muestre su ventana podría no coincidir.

En Nova, todos los cortes de graves y agudos son de 24 dB por octava y la compensación automática de volumen está encendida.

### Voz
**Nova**

| Filtro | Frecuencia | Ganancia | Q | Para qué |
|---|---|---|---|---|
| Corte de graves | 90 Hz | | | Quitar golpes y retumbe |
| Banda I, campana | 200 Hz | −4 dB | 1,2 | Quitar la «bola» |
| Banda III, estante agudo | 10 kHz | +3 dB | 0,5 | Dar aire |
| Banda IV, campana dinámica | 6,3 kHz | 0 dB | 2,0 | De-esser: ratio 4:1, ataque 2 ms, relajación 80 ms, umbral 0 dB |

> **Sobre el de-esser:** las notas de trabajo recomendaban un umbral de unos −30 dB, pero en el proyecto está guardado en **0 dB**. Con ese valor puede que apenas actúe. Está así desde la primera mezcla conservada, de modo que la versión aprobada ya suena de esta forma.

**Kotelnikov:** umbral −20 dB, ratio 3:1, ataque 5 ms, relajación 50 ms (picos) y 200 ms (RMS), codo suave 6 dB, peak crest 3 dB, ganancia de salida +3 dB. Reduce 4 o 5 dB en los estribillos.

**Automatización de volumen:** evita que la voz se hunda al entrar la banda.

| Tiempo | 0 a 30 s | 30,8 a 34 s | 35,5 s | Desde 45 s |
|---|---|---|---|---|
| Voz | 0 dB | +3,5 dB | +0,8 dB | +1 dB |

### Voz (apertura izquierda y derecha)
Dos copias muy bajas de la voz, para abrirla sin moverla del centro. Llevan el mismo Nova y Kotelnikov que la voz.
- **Retraso:** 13 ms la izquierda y 21 ms la derecha.
- **Automatización:** +3 dB hasta 34 s, y baja hasta 0 dB en 48 s.

### Voz intro (cuerpo)
Copia de la voz, más cálida y comprimida, que solo suena de 0:00 a 1:02. Después del mismo Nova y Kotelnikov que la voz lleva:
- **rbj4eq:** +5 dB en 315 Hz, +4 dB en 500 Hz, +3 dB en 1,2 kHz y −1 dB en 3,2 kHz.
- **1175 (compresor):** umbral −26 dB, ratio 4, ganancia +4 dB, ataque 200 µs, relajación 200 ms, mezcla 100 %.
- **Saturation:** 50 %.
- **Automatización:** 0 dB hasta 34 s, −2 en 38 s, −5 en 46 s, −10 en 60 s y −40 en 62 s. Así se apaga poco a poco durante la estrofa.

### Intro (teclado ambiental)
- **Clip:** de 0 a 36 s, con salida de 0,5 s.
- **rbj4eq:** +4 dB en 315 Hz, +3 dB en 500 Hz y +2 dB en 1,2 kHz, para darle calor.

### Teclado (marimba)
Es la protagonista de la canción.
- **Nova:** corte de graves en 100 Hz.
- **rbj4eq:** −2,5 dB en 500 Hz para quitar barro, +2 dB en 1,2 kHz para el sonido de madera y +3,5 dB en 3,2 kHz para marcar el golpe.
- **volume:** +4 dB, para entrar con más fuerza en la saturación.
- **Saturation:** 60 %.

**Automatización de volumen** (también en la pista de eco y color)

| Tiempo | Volumen |
|---|---|
| 0 s | +1,5 dB |
| 30 a 37 s | −0,5 dB, para dejar sitio a la voz |
| 46 a 61 s | +1,5 dB |
| Estribillos: 61,7 a 76 · 107,8 a 137,3 · 175,2 a 205,9 s | 0 dB |
| Entre estribillos | +1,5 dB |
| Desde 206,6 s | +1 dB |

### Marimba (eco y color)
Copia de la marimba, por debajo de la principal, que aporta un eco a ritmo de lado a lado.
- **hpflpf:** corte de graves en 300 Hz.
- **Nova:** corte de graves en 100 Hz.
- **rbj4eq:** −6 dB en 160 Hz, +2 dB en 1,2 kHz y +4 dB en 3,2 kHz.
- **chorus_stereo:** 18 ms, 2 voces, 0,4 Hz, desafinación 0,5, efecto −3 dB, original −3 dB, diferencia entre canales 0,1 Hz.
- **delay_pong:** 318 ms, repetición −11 dB, solo el eco (sin señal original), anchura 90 %.

### Guitarra
**Nova:** corte de graves en 110 Hz, −3 dB en 250 Hz (campana, Q 1) y +2 dB desde 5 kHz (estante, Q 0,6).

**Automatización:** 0 dB al principio, −2 dB de 29 a 37 s y de vuelta a 0 dB en 47 s.

### Guitarra (apertura derecha)
Copia en mono de la guitarra, **retrasada 22 ms**, para que envuelva. Lleva el mismo Nova y la misma automatización.

### Bajo
- **Gateway:** amplificador `NAM/Ampeg SVT - MD 421.nam`, mezclado al **40 %** con el sonido directo. Entrada +6 dB, graves, medios y agudos en 5, salida 0 dB, sin puerta de ruido ni altavoz añadido.
- **Nova:** corte de graves en 35 Hz, corte de agudos en 5 kHz y +2 dB en 800 Hz (campana, Q 1), para que se distingan las notas.

### Batería
**Nova:** −3 dB en 70 Hz (campana, Q 1), +4 dB en 3 kHz (campana, Q 0,6) y +3 dB en 6,3 kHz (campana, Q 1,5). Devuelve parte del brillo que perdió el MP3.

### Reverb
- **hpflpf:** corte de graves en 250 Hz.
- **Valhalla Supermassive:** modo Gemini, mezcla 100 %, retardo 60 ms, feedback 40 %, densidad 60 %, modulación 20 % a 0,50 Hz, warp 0 %, anchura 100 %, corte de graves 250 Hz y de agudos 6 kHz. El modo, el retardo y la velocidad de modulación son los anotados al ajustarla, porque el proyecto los guarda en una escala interna.

---

## 6. Máster

Fader a 0 dB. Cadena, en orden:

1. **Nova:** −1,5 dB por debajo de 120 Hz (estante, Q 0,4), +1 dB en 1 kHz (campana, Q 0,5) y +2 dB desde 6 kHz (estante, Q 0,6). Acerca el timbre al del CD.
2. **Kotelnikov:** umbral −21 dB, ratio 2:1, ataque 20 ms, relajación 150 ms (picos) y 300 ms (RMS), codo suave 6 dB, peak crest 3 dB, sin ganancia añadida. Compresión ligera, de 1 o 2 dB, para unir la mezcla.
3. **LoudMax:** umbral −8 dB, techo −1 dB, con detección de picos entre muestras (ISP) activada, según las notas.
4. **Youlean Loudness Meter 2:** solo mide.

---

## 7. Exportación, etiquetas y portada

- **Formatos:** WAV de 24 bits a 44,1 kHz y MP3 a 320 kbps, en la misma pasada y con 1 segundo de cola.
- **Etiquetas:** título, grupo, maqueta, pista, fecha, lugar, local, origen y enlaces. Las pone `Herramientas/etiquetar.py` sin tocar el audio.
- **Portada:** diseño propio, en `Recursos/Portada`.

---

## 8. Medidas

| | CD original | Mezcla definitiva |
|---|---|---|
| Volumen integrado | −13,2 LUFS | **−12,1 LUFS** |
| Pico real | +0,1 dB (recorta) | **−1,0 dB** (WAV) y −0,8 dB (MP3) |
| Rango dinámico (LRA) | 9,1 | **6,9** |
| Barro: zona de 250 a 500 Hz respecto al resto | −9,3 dB | **−11,4 dB** |

---

## 9. Todo lo que se probó

Cada prueba que dejó archivos tiene su *commit*, con lo que se hizo, el resultado, el proyecto y los scripts. De los audios solo se guarda la última versión, para no llenar el repositorio (ver la [sección 10](#10-cómo-rehacerlo)). Las filas marcadas con ✔ siguen en la mezcla final.

### Material de partida

| Prueba | Resultado |
|---|---|
| Separar el MP3 en voz e instrumental con UVR | Peor que mvsep, y deja los instrumentos juntos |
| Separar el MP3 con mvsep.com | Buena separación, pero solo en MP3 y sin agudos. ✔ De aquí salen la batería y la intro |
| Pasar iZotope RX a todas las pistas para quitar ruido | No se hizo: habría resaltado los defectos de la separación |
| Extraer la canción del CD y separarla con UVR | ✔ Fuente principal |

### Pasar la canción a MIDI
La idea era tocar las mismas notas con instrumentos virtuales.

| Prueba | Notas (bajo, piano, guitarra) | Resultado |
|---|---|---|
| Transcripción directa | 468 · 1060 · 931 | Desincronizada y con notas sueltas |
| Ajustada al pulso de la batería, en 4/4 | 268 · 597 · 548 | Sigue fallando: la canción va en 12/8 |
| Ajustada en 12/8 | 265 · 597 · 548 | Encaja el ritmo, pero faltan notas graves del bajo |
| Bajo detectado hasta la quinta cuerda, piano en acordes | 982 · 928 · 548 | El piano mejora un poco; el bajo inventa notas |

**Se abandonó:** se decidió conservar las interpretaciones grabadas.

### Voz

| Prueba | Resultado |
|---|---|
| Quitar reverb y eco con UVR-DeEcho-DeReverb | ✔ Es la voz de la mezcla |
| Rellenar 78 apagones (54 s) con la voz de mvsep | Suena como un retardo: el MP3 va a otra velocidad |
| Quitar la reverb a esa voz combinada | No arregla el retardo |
| Limpiar a mano las manchas de la voz | Se preparó agrupando los clips; se decidió no borrar nada |

### Final del bajo
La pista de bajo se queda muda desde 4:22.

| Prueba | Resultado |
|---|---|
| Pasar al bajo los graves de la guitarra (menos de 400 Hz) | Están las tres notas, con otro timbre |
| Empalmar el bajo de mvsep | Buen timbre, pero se pierde el ritmo y se repiten dos notas |
| Dejar que el bajo se diluya en la guitarra | ✔ |

### Marimba y teclado

| Prueba | Resultado |
|---|---|
| Sumar Piano y Other de Demucs | Recoge el sintetizador de la intro y pierde la marimba |
| xlance MSR Keys, unido a Piano+Other en la intro | La marimba, espectacular; la intro, difuminada |
| Solo xlance desde 0:29, con la intro en otra pista | ✔ |

### Intro

| Prueba | Resultado |
|---|---|
| Instrumental del CD hasta 0:31 | Se cuelan caja y toms, y hay un ruido agudo con rebotes |
| La misma, cortada antes del redoble (0:29,5) | Sigue el ruido |
| Con corte por encima de 9 kHz | Un poco mejor; se sigue oyendo |
| Con reducción de ruido por IA (UVR DeNoise) | Un poco mejor; no desaparece |
| Suma de las pistas de Demucs, con batería | Siguen los ruidos |
| Suma de las pistas de Demucs, sin batería | Sin rebotes, pero opaca |
| La anterior, con la batería a −12 dB | Menos limpia que la siguiente |
| La misma sin batería, con brillo por ecualización | La mejor de esta tanda; se usó en el primer proyecto |
| Con cola larga del sintetizador hasta 0:35 | ✔ La idea se queda; aparece una distorsión |
| Sin la pista Other | No suena mal |
| Con Other cortada por encima de 3,5 kHz | La mejor de las sacadas del CD |
| Piezas del MP3 alineadas con el CD | Sin distorsión, con pocos agudos |
| Piezas del MP3 con brillo | Finalista |
| Instrumental del MP3 entera | Finalista; muy clara, con los agudos apagados |
| Instrumental del MP3 con brillo | ✔ La más parecida al CD |

### Batería
La del CD lleva pegado un eco de la caja, feo y fuera de tempo.

| Prueba | Resultado |
|---|---|
| Dividirla en piezas con DrumSep | Solo sirven bombo y caja; el resto es casi ruido |
| Reforzar con el bombo y la caja separados | Traían el mismo eco |
| Quitar la reverb con IA, en la batería completa y en la caja | La cola solo cambia 1 dB |
| Acortar las colas con un transient shaper | Ayuda, pero no basta |
| Restar la caja y bajar 9 dB tras cada golpe | El eco se oye prácticamente igual |
| Samples de caja y bombo en todos los golpes detectados (288 y 323) | Sobran golpes: el detector tomaba los ecos por golpes |
| Samples con la batería original 12 dB por debajo | Vuelve el eco |
| Samples solo en los golpes reales (159 y 304) | Funciona, pero faltan charles y platos |
| Con los agudos de la batería original (más de 6 kHz) | Ruido y algo de eco |
| Con samples de charles y platos (662 y 47 golpes) | Charles desacompasado y platos fuera de tiempo |
| Batería sintética, con charles en todas las corcheas | Va retrasada, y ese no es el charles de la canción |
| Batería sintética, con charles en falso 4x4 | Cambia algún bombo por caja y se desincroniza al final |
| La batería del MP3, alineada con el CD | ✔ «Suena de lujo» |

Los samples eran comerciales (Drumdrops), así que en el historial están los scripts y los golpes en MIDI, pero no los samples.

### Mezcla

| Prueba | Volumen | Resultado |
|---|---|---|
| Primera mezcla completa | −13,6 LUFS | Más oscura que el CD: unos 2 dB menos de agudos |
| Máster más brillante | −12,7 LUFS | ✔ |
| Muy abierta en estéreo | | Exagerada |
| Abierta con moderación | | ✔ |
| Marimba protagonista e intro con cuerpo: tres ajustes | −12,2 LUFS | ✔ El más contenido. La voz se hunde al entrar la banda y aparece barro (−10,0 dB) |
| Paso gradual de la intro a la estrofa | | ✔ La voz pasa de −4,7 a +2,5 dB respecto a la banda |
| Ecos en la voz de la intro | −11,9 LUFS | Descartados |
| Ecos y halo a la octava aguda | | Descartados |
| Coros afinados en el segundo estribillo (8 notas) | | ✔ Mejora; el retoque de 2:12 no era correcto |
| Coros afinados en los tres estribillos (17 notas) | | ✔ |
| Coros cortos en 14 palabras | | Innecesario: una vez afinados, ya no chocan |
| Coro de 2:12 corregido aparte | | ✔ |
| Nueve notas del bajo corregidas | | ✔ |
| Menos barro, recorte fuerte (−1 dB en 315 Hz y −4 en 500 Hz) | | Descartado |
| Menos barro, recorte suave (−2,5 dB en 500 Hz) | −12,1 LUFS | ✔ Barro en −11,4 dB. Mezcla definitiva |

### Lo que no se conserva
- El bajo del intento de MIDI en 12/8, que se sobrescribió al corregirlo.
- El primer empalme del final del bajo y el proyecto del recorte fuerte de barro, que se han regenerado con sus mismos scripts.
- Los audios intermedios no están en el historial: ni las pistas anteriores a la definitiva ni las mezclas exportadas de cada prueba. Se conservan los proyectos, los ajustes y los scripts con que se hicieron.
- Tampoco se han subido los clips cortos de comparación ni los restos de cada separación (la reverb quitada, el ruido quitado, las instrumentales), porque se pueden volver a sacar.

---

## 10. Cómo rehacerlo

- **Cambiar la mezcla:** abrir el proyecto en Reaper. Cómo prepararlo en otro equipo está en [README.md](README.md).
- **Volver a exportar:** `python Herramientas/exportar.py` y después `python Herramientas/etiquetar.py`.
- **Rehacer una pista separada:** seguir la [sección 3](#3-cómo-se-obtuvo-cada-pista) desde `01_Originales` y `02_Pistas_separadas/Material_de_apoyo`.
- **Volver a una prueba anterior:** el historial de Git tiene un commit por prueba, con el mismo `Dime.rpp`. El mensaje cuenta qué se probó y qué resultado dio.
  1. `git log --oneline` enseña la lista y `git show --stat <commit>`, el mensaje completo.
  2. En Windows, desde la carpeta del proyecto, esto saca el proyecto de entonces sin tocar el actual:

     ```
     cmd /c "git cat-file --filters <commit>:03_Proyectos_Reaper/Dime.rpp > 03_Proyectos_Reaper\_tmp_prueba.rpp"
     ```
  3. Al abrir `_tmp_prueba.rpp` suena aquella mezcla **con las pistas definitivas**, porque los audios de entonces no se guardan: la voz lleva ya los coros afinados y el bajo, sus notas corregidas. Sirve desde el commit «Eliminar los refuerzos de bombo y caja del CD»; a los proyectos anteriores les faltan pistas.

  En las pruebas de batería del principio hace falta además el plugin gratuito kHs Transient Shaper (Kilohearts Essentials).

**Scripts usados** (`Herramientas/historico`). Son una referencia: conservan las rutas antiguas y no funcionan tal cual.

| Script | Qué hizo |
|---|---|
| `midi_transcribir.py`, `midi_bajo_y_acordes.py` | Pasar a MIDI (abandonado) |
| `cola_uvr.ps1` | Separaciones con UVR |
| `voz_combinar.py`, `bajo_empalmar_final.py`, `teclado_montar.py` | Rellenar la voz, empalmar el final del bajo y unir los teclados (descartado) |
| `proyecto_tempo.py`, `proyecto_crear.py` | Mapa de tempo y primer proyecto de Reaper |
| `golpes_bateria.py`, `bateria_bajar_eco.py`, `bateria_samples.py`, `estructura.py`, `bateria_sintetica.py` | Detectar golpes, bajar el eco, samples y batería sintética |
| `bateria_medir_desfase.py`, `bateria_alinear.py`, `bateria_comprobar.py` | Medir, alinear y comprobar la batería |
| `intro_alinear.py`, `intro_montar.py` | Alinear y montar la intro |
| `coros_localizar_notas.py`, `coros_afinar_y_acortar.py`, `coros_afinar_2m12.py` | Localizar y afinar los coros |
| `bajo_transcribir.py`, `bajo_notas_y_acordes.py`, `bajo_corregir.py` | Transcribir, revisar y corregir el bajo |
| `mezcla_equilibrio.py`, `mezcla_equilibrio_aplicar.py` | Volúmenes de partida |
| `mezcla_apertura.py`, `mezcla_marimba_y_voz_intro.py`, `mezcla_marimba_ajuste.py`, `mezcla_intro_a_estrofa.py`, `mezcla_quitar_ecos.py`, `mezcla_menos_barro.py` | Apertura, marimba, paso de la intro a la estrofa y barro |

Varios scripts cambiaron de una prueba a otra; aquí está el último, y los anteriores, en el historial.

Los mapas de alineación están en `Herramientas/historico/datos`.
