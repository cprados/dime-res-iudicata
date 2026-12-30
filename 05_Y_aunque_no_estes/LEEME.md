# Y aunque no estés

Máster nuevo de la misma interpretación que `Dime`, mezclado aparte en diciembre de 2026, con los coros y el bajo corregidos. Va un 1,3 % más lento que el CD y unas 34 centésimas más grave.

No se ha remezclado: al máster de partida solo se le han cambiado las notas de abajo. Un limitador frena los pocos picos que se pasaban al moverlas (2,1 dB como mucho, en un 3 % de la canción).

| Archivo | Qué es | En GitHub |
|---|---|---|
| `Y_aunque_no_estes.wav` / `.mp3` | **La versión definitiva**, al mismo volumen que el máster de partida | Sí |
| `Herramientas` | Scripts usados. Son referencia, no se ejecutan tal cual | Sí |
| `Alternativas` | La misma corrección sin limitador (2,9 dB más baja) y otra con −3 dB en 38 Hz y +2 dB desde 6 kHz | No |
| `Intermedios` | Coro y bajo separados, antes y después, y la voz principal (FLAC de 16 bits, 3 dB más bajos) | No |

## Coros: el Re, bajado a la altura de la banda
Cifras en centésimas de semitono respecto a la banda. Todas quedan en +2.

| Minuto | Estaba | Minuto | Estaba | Minuto | Estaba |
|---|---|---|---|---|---|
| 1:03,6 | +42 | 1:52,3 | +21 | 2:15,4 | +41 |
| 1:05,6 | +23 | 1:58,0 | +47 | 3:07,3 | +43 |
| 1:11,3 | +45 | 2:00,0 | +40 | 3:09,2 | +39 |
| 1:13,3 | +41 | 2:05,8 | +40 | 3:15,2 | +38 |
| 1:50,3 | +47 | 2:07,8 | +18 | 3:17,1 | +26 |
| | | 2:13,5 | +43 | 3:22,9 · 3:24,8 | +55 · +54 |

## Bajo
| Minuto | Corrección |
|---|---|
| 2:41,1 · 2:42,5 · 3:42,8 · 3:58,2 · 4:13,6 | La sube a La# (el acorde es Si con séptima mayor) |
| 2:54,5 | Do, 25 centésimas bajo |
| 3:36,9 · 3:50,3 | Fa, 70 y 50 centésimas bajo |

El Si bemol que se corrigió en `Dime` (3:09,8 del CD; aquí 3:13,6) ya está afinado en este máster.

## Medidas
| | Máster de partida | Definitiva | Sin limitador |
|---|---|---|---|
| Volumen | −9,2 LUFS | −9,2 LUFS | −12,1 LUFS |
| Pico real | −0,2 dB | −0,2 dB | −1,0 dB |
| Rango dinámico (LRA) | 4,0 | 4,0 | 4,0 |

## Cómo se hizo
1. Alinear el máster con el CD para trasladar los instantes ya localizados en `Dime`.
2. Separar voz y bajo con Demucs `htdemucs_6s`, y la voz principal con `karaoke_bs_roformer_anvuew`. El coro es la voz menos la principal.
3. Mover cada nota armónico a armónico y sumar al máster solo la diferencia (`corregir.py`).
4. Igualar el volumen al del máster de partida, con un limitador que solo actúa en los picos que se pasan (`igualar.py`).
