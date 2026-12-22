"""Pone las etiquetas y la portada a 04_Canciones/Dime.wav y Dime.mp3, sin tocar el audio.

    python Herramientas/etiquetar.py

Ejecutar después de cada exportación. Se puede repetir: sustituye las etiquetas anteriores.
Solo reemplaza cada archivo si los datos de audio son idénticos byte a byte.
"""
import os, struct
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PORTADA = RAIZ / "Recursos/Portada/portada.jpg"
TITULO, GRUPO = "Dime", "Res Iudicata"
ALBUM, PISTA, GENERO, ANIO = "Maqueta La Factoría-59 1996-11", "9", "Pop/Funk", "1996"  # como en el MP3 antiguo
ENLACES = (("La Factoría de Músicos (Cinco Días)", "https://cincodias.elpais.com/directorio-empresas/empresa/237924/la-factoria-de-musicos"),
           ("Fábrica de músicos (El País, 19-4-1994)", "https://elpais.com/diario/1994/04/19/madrid/766754689_850215.html"))
CAMPOS = (("Lugar de grabación", "La Factoría de Músicos, calle Luis Peidró, Madrid"),
          ("Local de ensayo", "59"),
          ("Fecha de grabación", "Noviembre de 1996 (varios días; no se conservan las fechas de inicio y fin)"))
NOTA = ("Dime, de Res Iudicata. Grabada en noviembre de 1996, durante varios días (no se conservan las fechas de inicio y fin), "
        "en La Factoría de Músicos, calle Luis Peidró, Madrid, en el local de ensayo del grupo, el 59. "
        "Remezclada y remasterizada en 2026. Sobre el local: " + " y ".join(u for _, u in ENLACES))

def u16(s): return b"\xff\xfe" + s.encode("utf-16-le")

def id3():
    def marco(i, d): return i.encode() + struct.pack(">IH", len(d), 0) + d
    m = b"".join(marco(i, b"\x01" + u16(v)) for i, v in (
        ("TIT2", TITULO), ("TPE1", GRUPO), ("TPE2", GRUPO), ("TALB", ALBUM), ("TRCK", PISTA),
        ("TCON", GENERO), ("TYER", ANIO), ("TRDA", "Noviembre de 1996")))
    # Idioma XXX y Latin-1: es la única variante probada que el Explorador de Windows muestra en un MP3
    m += marco("COMM", b"\0XXX\0" + NOTA.encode("latin-1"))
    m += b"".join(marco("TXXX", b"\x01" + u16(k) + b"\0\0" + u16(v)) for k, v in CAMPOS)
    m += b"".join(marco("WXXX", b"\x01" + u16(k) + b"\0\0" + u.encode("ascii")) for k, u in ENLACES)
    m += marco("APIC", b"\0image/jpeg\0\x03\0" + PORTADA.read_bytes())
    m += b"\0" * 1024
    n = len(m)
    return b"ID3\x03\0\0" + bytes((n >> k) & 127 for k in (21, 14, 7, 0)) + m

def id3v1():
    c = lambda s, n: s.encode("latin-1")[:n].ljust(n, b"\0")
    return b"TAG" + c(TITULO, 30) + c(GRUPO, 30) + c(ALBUM, 30) + c(ANIO, 4) + c("La Factoría, local 59", 28) + bytes((0, int(PISTA), 255))

def audio_mp3(b):
    if b[:3] == b"ID3":
        b = b[10 + sum(x << k for x, k in zip(b[6:10], (21, 14, 7, 0))):]
    return b[:-128] if b[-128:-125] == b"TAG" else b

def trozos(b):
    assert b[:4] == b"RIFF" and b[8:12] == b"WAVE"
    p, r = 12, []
    while p + 8 <= len(b):
        i, n = struct.unpack("<4sI", b[p:p + 8]); r.append((i, b[p + 8:p + 8 + n])); p += 8 + n + (n & 1)
    return r

def trozo(i, d): return i + struct.pack("<I", len(d)) + d + b"\0" * (len(d) & 1)

def wav(b):
    info = b"INFO" + b"".join(trozo(i, v.encode("cp1252") + b"\0") for i, v in (
        (b"INAM", TITULO), (b"IART", GRUPO), (b"IPRD", ALBUM), (b"ITRK", PISTA), (b"IGNR", GENERO), (b"ICRD", ANIO), (b"ICMT", NOTA)))
    q = [(i, d) for i, d in trozos(b) if i not in (b"id3 ", b"ID3 ") and not (i == b"LIST" and d[:4] == b"INFO")]
    c = b"WAVE" + b"".join(trozo(i, d) for i, d in q + [(b"LIST", info), (b"id3 ", id3())])
    return b"RIFF" + struct.pack("<I", len(c)) + c

def guardar(f, nuevo, audio):
    tmp = f.with_name("_tmp_" + f.name); tmp.write_bytes(nuevo)
    if audio(tmp.read_bytes()) != audio(f.read_bytes()):
        tmp.unlink(); raise SystemExit(f"ERROR: el audio cambiaría en {f.name}; no se ha tocado")
    os.replace(tmp, f); print("Etiquetado", f.name)

if __name__ == "__main__":
    f = RAIZ / "04_Canciones/Dime.mp3"
    guardar(f, id3() + audio_mp3(f.read_bytes()) + id3v1(), audio_mp3)
    f = RAIZ / "04_Canciones/Dime.wav"
    guardar(f, wav(f.read_bytes()), lambda b: [d for i, d in trozos(b) if i in (b"fmt ", b"data")])
