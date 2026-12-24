"""Arregla los proyectos después de mover o copiar la carpeta Dime a otro sitio.

Los audios se buscan a partir de la propia carpeta y no hay que tocarlos. La única dirección completa es la
del ampli del bajo (plugin Gateway), guardada en base64 dentro de cada .rpp. Este script la cambia por la de
la carpeta NAM actual y comprueba que no falte ningún audio. Se puede repetir sin peligro.

    doble clic en ARREGLAR_RUTAS.bat, o bien: python Herramientas/arreglar_rutas.py
"""
import base64, os, re, struct, subprocess, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PROY = RAIZ / "03_Proyectos_Reaper"
GATEWAY = re.compile(r'(?m)^( *)<VST "VST3: Gateway [^\r\n]*\r?\n(.*?)^ *>', re.S)

def arreglar_bloque(m):
    """Cabecera (60 bytes, con el tamaño del estado en el byte 48) + estado + cola con el nombre del preset."""
    sangria, lineas = m[1] + "  ", m[2].split()
    cab, est, cola = base64.b64decode(lineas[0]), b"".join(map(base64.b64decode, lineas[1:-1])), lineas[-1]
    n = struct.unpack_from("<I", cab, 48)[0]
    comp = struct.unpack_from("<I", est, 0)[0]
    if len(cab) != 60 or n != len(est) or comp + 16 != n:
        raise ValueError("formato de Gateway desconocido")
    r = re.search(rb"[^\x00]+\.nam", est[8:])
    if not r:
        return m[0], None
    fin = 8 + r.end()
    ini = next((i for i in range(12, fin) if struct.unpack_from("<I", est, i - 4)[0] == fin - i), None)
    if ini is None:
        raise ValueError("no encuentro la ruta del ampli")
    vieja = est[ini:fin].decode("utf-8")
    nueva = RAIZ / "NAM" / re.split(r"[\\/]", vieja)[-1]
    if not nueva.exists():
        raise ValueError(f"falta el ampli {nueva}")
    if vieja == str(nueva):
        return m[0], None
    b = str(nueva).encode("utf-8"); d = len(b) - (fin - ini)
    est = struct.pack("<I", comp + d) + est[4:ini - 4] + struct.pack("<I", len(b)) + b + est[fin:]
    cab = cab[:48] + struct.pack("<I", len(est)) + cab[52:]
    trozos = [cab] + [est[i:i + 96] for i in range(0, len(est), 96)]
    cuerpo = "\r\n".join([sangria + base64.b64encode(t).decode() for t in trozos] + [sangria + cola])
    return m[0][:m.start(2) - m.start()] + cuerpo + "\r\n" + m[1] + ">", vieja

def main():
    if os.name == "nt" and "reaper.exe" in subprocess.run(["tasklist"], capture_output=True, text=True, errors="replace").stdout.lower():
        sys.exit("Reaper está abierto: ciérralo y vuelve a ejecutar esto.")
    print("Carpeta:", RAIZ); errores = 0
    for p in sorted(PROY.glob("*.rpp")):
        t = p.read_bytes().decode("utf-8"); cambios = []
        def sub(m):
            s, vieja = arreglar_bloque(m)
            if vieja: cambios.append(vieja)
            return s
        try:
            nuevo = GATEWAY.sub(sub, t)
            if cambios:
                tmp = p.with_suffix(".tmp"); tmp.write_bytes(nuevo.encode("utf-8")); os.replace(tmp, p)
            estado = "ampli corregido" if cambios else "ya estaba bien"
        except ValueError as e:
            estado, errores = f"ERROR: {e}", errores + 1
        faltan = [r for r in set(re.findall(r'(?m)^\s+FILE "([^"]+)"', t)) if not (PROY / r.replace("\\", "/")).exists()]
        errores += len(faltan)
        print(f"  {p.name}: {estado}" + (f" | FALTAN AUDIOS: {', '.join(faltan)}" if faltan else ", audios bien"))
    print("Todo correcto." if not errores else f"Hay {errores} problema(s).")
    sys.exit(1 if errores else 0)

if __name__ == "__main__":
    main()
