# Dime: contexto para continuar el trabajo

Notas para Claude Code, y para cualquiera que quiera seguir con la mezcla.

Remaster de una maqueta de los 90 del grupo Res Iudicata. Se ha partido solo de la mezcla estéreo. Carpetas: ver `README.md`. Origen de la canción, obtención de cada pista y todos los ajustes de la mezcla: ver `INVENTARIO.md`.

Hay un solo proyecto, `03_Proyectos_Reaper/Dime.rpp`, con la mezcla aprobada. El historial de Git tiene un commit por cada prueba y cada mezcla, también las descartadas, siempre sobre los mismos archivos; la lista comentada está en `INVENTARIO.md`, sección 9.

## Cómo trabajar
- Responder en el idioma de quien pregunte.
- Claude no oye: medir, decir qué se ha medido y pedir que se escuchen puntos concretos (minuto y qué buscar).
- No poner números de versión en nombres ni textos: los cambios se hacen sobre los mismos archivos (`Dime.rpp`, `Voz.wav`, `Bajo.wav`…) y cada prueba es un commit que explica qué cambia, por qué y qué resultado dio, aunque se descarte. Antes de editar, comprobar que lo anterior está en un commit. Los audios (WAV y MP3) solo están en su última versión: no subir los de una prueba hasta que se apruebe. Para comparar con un estado anterior, sacar su proyecto con `cmd /c "git cat-file --filters <commit>:03_Proyectos_Reaper/Dime.rpp > 03_Proyectos_Reaper\_tmp_prueba.rpp"` y borrarlo después: suena con las pistas actuales, no con las de entonces. Si cambia la mezcla, actualizar también INVENTARIO y este archivo.
- Criterios del grupo para la mezcla: marimba (o campanitas) protagonista, "es lo bonito de la canción"; voz siempre por delante de la banda; nada de ecos ni halo en la intro; apertura moderada; sin duplicar golpes de batería del CD.
- Preferencia por herramientas gratuitas. Pedir permiso antes de descargar, publicar o borrar.

## Técnica
- Los `.rpp` son texto: volúmenes, paneos, envíos (`AUXRECV`), envolventes (`VOLENV2`) y JSFX se editan directamente. Los VST guardan su estado en base64: esos ajustes, mejor en Reaper (los de TDR Nova y Kotelnikov se leen decodificándolo: contiene XML). En `rbj4eq` las opciones de frecuencia cuentan desde 0: el valor 2 de la segunda banda es 500 Hz, no 250.
- El de-esser de la voz (Nova, banda IV) tiene el umbral guardado en 0 dB, no en los −30 recomendados; puede que apenas actúe. La mezcla aprobada suena así: no cambiarlo sin consultarlo.
- Editar los `.rpp` con Reaper cerrado.
- `AUXRECV n` usa el índice de pista desde 0: añadir pistas nuevas al final para no descolocarlos.
- Exportar: `python Herramientas/exportar.py` (~1 min, usa el Reaper instalado) reemplaza `Dime.wav` y `Dime.mp3`; con `--salida` exporta una prueba aparte. Después, `python Herramientas/etiquetar.py` pone etiquetas y portada sin tocar el audio. Medir: `python Herramientas/medir.py <canciones> CD` (numpy, scipy, soundfile).
- Si se mueve la carpeta: ejecutar `ARREGLAR_RUTAS.bat` con Reaper cerrado. La única ruta absoluta es la del `.nam` en el estado de Gateway (pista Bajo); si falla, o si falta la carpeta `NAM` (no está en GitHub, ver `README.md`), el bajo suena sin ampli y pierde unos 6 dB entre 40 y 120 Hz.
- Dos exportaciones iguales difieren unos 25 dB por debajo de la señal (modulación de reverb y chorus): es normal.
- Los scripts de `Herramientas/historico` conservan las rutas antiguas; `movimientos_carpeta_2026-12-21.csv` da la equivalencia. Son referencia, no se ejecutan tal cual.
- Objetivo de volumen: entre −14 y −12 LUFS, pico real −1 dB. La mezcla actual mide −12,1 LUFS.
- En Windows, `python3` puede ser el acceso directo de la Store y colgarse.

## La canción
- Grupo: Res Iudicata. Grabada en noviembre de 1996 (varios días) en La Factoría de Músicos, calle Luis Peidró (Madrid), en el local de ensayo del grupo, el 59. Álbum, pista 9 y género Pop/Funk salen de las etiquetas del MP3 antiguo. Portada de diseño propio: `Recursos/Portada/portada.html`.
- 12/8, ~126 negras con puntillo por minuto (en Reaper, tempo 190,88), Do menor. La banda entra en 0:29-0:31.
- Estribillos: 61,7-76,0 · 107,8-137,3 · 175,2-205,9 s. Parte rara: 145-160 s y de 206 s al final.

## Decisiones y lo aprendido
- **Batería:** la del CD tiene un rebote de reverb que no se quitó con nada; las sintéticas y los samples tampoco convencieron. Se usa la separada del MP3 (mvsep), alineada con el CD segundo a segundo: el MP3 viene de una copia en cinta un 1,6 % más rápida y con fluctuación, no basta un factor fijo. Mapas en `Herramientas/historico/datos`.
- **Intro:** teclado sacado del `instrumental` de mvsep, alineado y con realce de brillo; el del CD distorsionaba.
- **Audio a MIDI:** probado y descartado, transcripciones inservibles. No volver a proponerlo.
- **Voz:** sin reverb (UVR DeEcho-DeReverb), en mono y centrada. Todas las voces del CD están 4 dB a la izquierda, así que la posición no sirve para separarlas.
- **Intro a estrofa:** al principio la voz pasaba de +2 a −4,7 dB respecto a la banda. Se arregló con envolvente en la voz, capa "Voz intro (cuerpo)" que se desvanece, y guitarra y marimba más suaves de 0:30 a 0:46.
- **Coros de los estribillos:** sostienen un Re3 sobre acorde de Sol que salía 20-80 centésimas alto. Se separó la voz principal con UVR y el modelo `karaoke_bs_roformer_anvuew` **pasándole la mezcla completa del CD con los canales compensados** (con la voz sola no distingue), y se bajó cada armónico por desplazamiento de fase (`historico/coros_afinar_y_acortar.py`, con la lista de notas e instantes).
- **Coros cortos: descartados.** Una vez afinado, el Re del coro sobre el Si de la voz principal es una tercera menor, consonante; lo que chirriaba era la desafinación.
- **Limpiar manchas de la voz: descartado.** Se decidió no borrar nada. Si se retoma: la voz está en cuatro pistas con el mismo WAV, así que hay que agrupar sus clips para que cada corte se haga en todas.
- **Coro de 2:12:** Re3 del coro unas 64 centésimas alto sobre el Si3 de la voz principal. Ahí la separación mezcla coro y voz principal, así que el método de los demás coros no sirve. Se bajó armónico a armónico sin separación, protegiendo los de la voz principal (`historico/coros_afinar_2m12.py`).
- **Bajo:** transcrito entero (485 notas) y comparado con los acordes. La línea es muy regular y casi todo encaja. En el .doc, el símbolo tras el acorde (sale como "(" al extraerlo) es séptima mayor. En la parte rara el .doc dice B7, pero guitarra y teclado tocan La#, es decir, Si con séptima mayor; el bajo daba La en 2:37,7 · 2:39,1 · 3:38,7 · 3:53,9 · 4:08,9 y se subió un semitono. Afinadas además 2:51,0 (Do), 3:09,8 (Sib), 3:32,8 y 3:46,1 (Fa). Script: `historico/bajo_corregir.py`. Aprobado.
- **Barro:** dar protagonismo a la marimba (+3 dB a 315 Hz, saturación, eco y más reverb) subió la zona de 250-500 Hz 1,6 dB. Se quitó ese refuerzo, se recortaron 2,5 dB a 500 Hz en la marimba y se pusieron cortagraves (JS hpflpf) en el eco (300 Hz) y la reverb (250 Hz): queda en −11,4 dB, frente a −10,0 antes de corregirlo y −11,6 antes de realzar la marimba.

## Y aunque no estés
- `05_Y_aunque_no_estes` es independiente de `Dime`: un máster nuevo de la misma interpretación, mezclado aparte. Va un 1,3 % más lento que el CD y unas 34 centésimas más grave; `Herramientas/map.npy` da la equivalencia de tiempos.
- Suena mejor que cualquier remezcla de pistas separadas con IA, así que solo se corrigen notas encima del máster, sumando la diferencia. No remezclarlo.
- En los textos y nombres de archivo no se nombra a quien lo mezcló.
- `Alternativas` e `Intermedios` no se suben a GitHub.

## Pendiente u opcional
- Caja más trabajada: la pista "Caja nueva (Sitala)" tiene los golpes preparados, sin sample cargado y en mute.
