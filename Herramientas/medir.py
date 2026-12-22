"""Mide volumen por secciones y bandas, y la apertura estéreo, comparando canciones con el CD.

    python medir.py Dime CD

Necesita numpy, scipy y soundfile. LUFS y pico real: ffmpeg -i X.wav -af ebur128=peak=true -f null -
"""
import sys
from pathlib import Path
import numpy as np, scipy.signal as ss, soundfile as sf

RAIZ = Path(__file__).resolve().parent.parent
SECCIONES = [("intro", 0, 29), ("entrada banda", 31, 38), ("estrofa 1", 31, 61), ("estribillo 1", 62, 76), ("estribillo 2", 108, 137),
             ("parte rara", 145, 160), ("estribillo 3", 175, 205), ("final", 206, 260)]
BANDAS = [(80, 200), (200, 500), (500, 1000), (1000, 2000), (2000, 4000), (4000, 8000), (8000, 16000)]
db = lambda v: 10 * np.log10(v + 1e-12)

for nombre in sys.argv[1:] or ["CD"]:
    f = RAIZ / "01_Originales/Dime_CD.wav" if nombre == "CD" else Path(nombre) if nombre.endswith(".wav") else RAIZ / f"04_Canciones/{nombre}.wav"
    x, sr = sf.read(f, dtype="float32", always_2d=True); x = x if x.shape[1] > 1 else np.repeat(x, 2, 1)
    print(f"\n{f.name}  {len(x)/sr:.1f} s\n{'':15} total | " + " ".join(f"{a:>6}" for a, _ in BANDAS) + " Hz | lados/centro 150-2k  2k-6k")
    for s, a, b in SECCIONES:
        y = x[int(a * sr):int(b * sr)]
        fr, P = ss.welch(y, sr, nperseg=8192, axis=0); df = fr[1]; P = P.sum(1)
        _, M = ss.welch(y.mean(1), sr, nperseg=8192); _, S = ss.welch((y[:, 0] - y[:, 1]) / 2, sr, nperseg=8192)
        k = lambda u, v: (fr >= u) & (fr < v)
        print(f"{s:15}{db((y**2).sum(1).mean()):6.1f} | " + " ".join(f"{db(P[k(u, v)].sum() * df):6.1f}" for u, v in BANDAS)
              + "    | " + "  ".join(f"{db(S[k(u, v)].sum() / M[k(u, v)].sum()):6.1f}" for u, v in ((150, 2000), (2000, 6000))))
