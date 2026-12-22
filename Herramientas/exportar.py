"""Exporta un proyecto de Reaper sin abrirlo a mano (WAV 24 bits + MP3).

    python exportar.py                             -> 04_Canciones/Dime.wav y Dime.mp3
    python exportar.py --salida C:/x/prueba.wav    -> prueba.wav y prueba.mp3, sin tocar la canción

Reaper debe estar cerrado. Tarda alrededor de un minuto. Reemplaza la canción anterior solo si la exportación
termina bien. El historial de Git no guarda las canciones de cada prueba: para conservar la anterior, copiarla antes.
Con --salida no sobrescribe nada.
"""
import argparse, os, re, subprocess, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PROY = RAIZ / "03_Proyectos_Reaper"

def buscar_reaper():
    for p in (os.environ.get("REAPER_EXE"), r"C:\Program Files\REAPER (x64)\reaper.exe", r"C:\Program Files\REAPER\reaper.exe",
              "/Applications/REAPER.app/Contents/MacOS/REAPER"):
        if p and Path(p).exists():
            return p
    sys.exit("No encuentro Reaper: indica su ruta en la variable REAPER_EXE")

def main():
    a = argparse.ArgumentParser(); a.add_argument("proyecto", nargs="?", default="Dime"); a.add_argument("--salida"); a = a.parse_args()
    nombre = a.proyecto.removesuffix(".rpp")
    salida = Path(a.salida).resolve() if a.salida else RAIZ / "04_Canciones" / f"{nombre}.wav"
    if a.salida and salida.exists():
        sys.exit(f"Ya existe {salida}: elige otro nombre")
    render = salida if a.salida else salida.with_name("_tmp_exportar.wav")
    for f in (render, render.with_suffix(".mp3")):
        if not a.salida: f.unlink(missing_ok=True)
    texto = (PROY / f"{nombre}.rpp").read_bytes().decode("utf-8")
    for r in set(re.findall(r'(?m)^\s+FILE "([^"]+)"', texto)):
        if not (PROY / r.replace("\\", "/")).exists():
            sys.exit(f"Falta el audio {r}")
    texto, n = re.subn(r"(?m)^  RENDER_FILE [^\r\n]*", lambda m: f'  RENDER_FILE "{render}"', texto)
    assert n == 1
    tmp = PROY / f"_tmp_{salida.stem}.rpp"
    tmp.write_bytes(texto.encode("utf-8"))
    try:
        subprocess.run([buscar_reaper(), "-nosplash", "-newinst", "-renderproject", str(tmp)], timeout=400)
    finally:
        tmp.unlink(missing_ok=True)
    hechos = [f for f in (render, render.with_suffix(".mp3")) if f.exists() and f.stat().st_size > 100_000]
    if len(hechos) != 2:
        sys.exit(f"ERROR: exportación incompleta; la canción anterior no se ha tocado ({render})")
    for f in hechos:
        os.replace(f, salida.with_suffix(f.suffix))
    print("OK", salida)

if __name__ == "__main__":
    main()
