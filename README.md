# Dime (remaster 2026)

Remezcla de «Dime», del grupo **Res Iudicata**, grabada en noviembre de 1996 en La Factoría de Músicos (calle Luis Peidró, Madrid), en el local de ensayo del grupo, el 59. Solo se conservaba la mezcla estéreo: las pistas se separaron con IA, se limpiaron y se remezclaron en Reaper.

**[INVENTARIO.md](INVENTARIO.md)** cuenta el origen de la canción, cómo se obtuvo cada pista y todos los filtros, ajustes y correcciones de la mezcla.

**La mezcla:** `03_Proyectos_Reaper/Dime.rpp`, exportada como `04_Canciones/Dime.wav` y `Dime.mp3`

**Cómo se llegó a ella:** el [historial](../../commits/main) tiene un *commit* por cada prueba y cada mezcla, desde el MP3 de partida hasta la versión final, con lo que se probó, por qué y qué resultado dio. Guarda los proyectos, los scripts y los MIDI de cada paso; de los audios, solo la última versión.

## Carpetas

| Carpeta | Contenido |
|---|---|
| `01_Originales` | Copia del CD, MP3 antiguo, letra y acordes |
| `02_Pistas_separadas` | Las pistas que usa la mezcla, una por instrumento. En `Material_de_apoyo`, el resto de lo necesario para rehacerlas |
| `03_Proyectos_Reaper` | El proyecto de la mezcla definitiva |
| `04_Canciones` | La canción terminada: `Dime.wav` y `Dime.mp3` |
| `05_Y_aunque_no_estes` | Otro máster de la misma interpretación, mezclado aparte, con los coros y el bajo corregidos. Se explica en su [LEEME.md](05_Y_aunque_no_estes/LEEME.md) |
| `NAM` | Amplificadores para el bajo. No mover ni renombrar. No están en GitHub, por ser de terceros |
| `Recursos` | MIDI de los golpes de caja y bombo, portada (`Portada`) y samples de batería (tampoco están en GitHub; la mezcla no los usa) |
| `Herramientas` | Scripts para exportar, etiquetar y medir; en `historico`, los usados durante el trabajo |

## Mover la carpeta o abrirla en otro equipo

1. Copia la carpeta entera; las rutas de los audios son relativas. Si la bajas de GitHub, usa `git clone` con [Git LFS](https://git-lfs.com) instalado: el botón **Download ZIP** puede traer los audios vacíos. Después descarga de [TONE3000](https://www.tone3000.com) la captura «Ampeg SVT Classic with 6x10» y guarda `Ampeg SVT - MD 421.nam` en una carpeta `NAM` dentro del proyecto. Sin él, el bajo suena sin ampli.
2. Instala [Reaper](https://www.reaper.fm) (7.86 o posterior) y estos plugins gratuitos en VST3: TDR Nova, TDR Kotelnikov, Gateway (Atkinson Advanced Modeling), Valhalla Supermassive, LoudMax y Youlean Loudness Meter 2.
3. Con Reaper cerrado, haz doble clic en `ARREGLAR_RUTAS.bat` (necesita Python). Corrige en el proyecto la dirección del ampli del bajo, que el plugin Gateway guarda completa, y avisa si falta algún audio. Hazlo cada vez que muevas la carpeta. A mano: pista **Bajo**, **Gateway**, y elegir `NAM/Ampeg SVT - MD 421.nam`.

## Continuar el trabajo

Aquí está lo necesario para que el grupo, o quien quiera colaborar, siga con la mezcla:

- `INVENTARIO.md` explica todo lo hecho y con qué ajustes.
- `CLAUDE.md` reúne los criterios del grupo, lo aprendido y lo que queda pendiente. Si usas Claude Code, ábrelo en esta carpeta y lo leerá solo.
- Hay un solo proyecto, `Dime.rpp`, y una sola pista por instrumento. Cada prueba se guarda sobre esos mismos archivos y se sube como un *commit* que explique qué cambia, por qué y qué resultado da, aunque se descarte. Los audios pesan mucho: súbelos solo cuando el cambio esté aprobado. Cómo volver a una anterior está en la [sección 10 del inventario](INVENTARIO.md#10-cómo-rehacerlo).
- Para proponer cambios o preguntar, abre un *issue* o un *pull request*.

## Derechos

La canción y la grabación pertenecen a sus autores e intérpretes. Para publicar versiones o usarlas en otra obra, pide permiso al grupo.
