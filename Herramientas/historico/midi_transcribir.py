import numpy as np, librosa, pretty_midi, mido, os, soundfile as sf

SR = 22050
grid = np.load('beats_s.npy')
K0 = 3  # beat index of first bar downbeat
M = (4 - K0 % 4) % 4 or 4  # lead-in beats before grid[0]           # beat times (s), one per quarter note
D = 'C:/Users/grupo/OneDrive/Escritorio/Dime/MIDI_v3'
os.makedirs(D, exist_ok=True)

beat_idx = np.arange(len(grid))
# beat positions: 0 at t=0, 1 at grid[0], 1+i at grid[i]  (same map as the MIDI tempo track)
T = np.concatenate([np.linspace(0, grid[0], M + 1)[:-1], grid])
B = np.arange(len(T), dtype=float)
P = grid[-1] - grid[-2]
def t2b(t):
    t = float(t)
    return float(np.interp(t, T, B)) if t <= T[-1] else B[-1] + (t - T[-1]) / P
def b2t(b):
    b = float(b)
    return float(np.interp(b, B, T)) if b <= B[-1] else T[-1] + (b - B[-1]) * P
def q(t, div=3):  # quantize to 1/3 of the dotted-quarter beat (corcheas en 12/8)
    return b2t(np.round(t2b(t) * div) / div)

def audio_onsets(s):
    y, _ = librosa.load(f'wav/dime_{s}.wav', sr=SR)
    return y, librosa.onset.onset_detect(y=y, sr=SR, hop_length=128, units='time', backtrack=True, delta=0.08)

# ---------- BASS: monophonic onset + pYIN pitch ----------
def bass_notes():
    y, on = audio_onsets('bass')
    hop = 256
    f0, voiced, prob = librosa.pyin(y, fmin=35, fmax=400, sr=SR, hop_length=hop, frame_length=2048)
    rms = librosa.feature.rms(y=y, hop_length=hop)[0]
    times = librosa.times_like(f0, sr=SR, hop_length=hop)
    thr = np.percentile(rms[rms > 0], 30)
    notes = []
    bounds = list(on) + [len(y) / SR]
    for a, b in zip(bounds[:-1], bounds[1:]):
        m = (times >= a + 0.02) & (times < b)
        if m.sum() < 3:
            continue
        v = voiced[m] & (rms[m] > thr)
        if v.sum() < 3:
            continue
        midi = librosa.hz_to_midi(f0[m][v])
        pitch = int(np.round(np.median(midi)))
        # note ends when energy drops / unvoiced for good
        idx = np.where(m)[0][v]
        end = times[idx[-1]] + hop / SR
        vel = int(np.clip(40 + 87 * rms[m].max() / rms.max(), 40, 127))
        notes.append([a, end, pitch, vel])
    return notes

# ---------- PIANO / GUITAR: strict Basic Pitch + onset check ----------
def poly_notes(s):
    _, on = audio_onsets(s)
    pm = pretty_midi.PrettyMIDI(f'out2/{s}/dime_{s}_basic_pitch.mid')
    out = []
    for n in pm.instruments[0].notes:
        near = np.min(np.abs(on - n.start)) if len(on) else 1
        dur = n.end - n.start
        if near > 0.07 and dur < 0.4:      # ghost note: no real attack and short
            continue
        if n.velocity < 35:
            continue
        out.append([n.start, n.end, n.pitch, n.velocity])
    return out

def quantize(notes, min_len=1/3, div=3):
    res = []
    for a, b, p, v in notes:
        qa = q(a, div)
        qb = q(b, div)
        if t2b(qb) - t2b(qa) < min_len:          # at least a semicorchea
            qb = b2t(t2b(qa) + min_len)
        res.append([qa, qb, p, v])
    # merge duplicates (same pitch, same start)
    seen = {}
    for a, b, p, v in res:
        k = (round(a, 3), p)
        if k not in seen or seen[k][1] < b:
            seen[k] = [a, b, p, v]
    res = sorted(seen.values())
    # same pitch overlapping -> cut previous
    last = {}
    for n in res:
        if n[2] in last and last[n[2]][1] > n[0]:
            last[n[2]][1] = n[0]
        last[n[2]] = n
    return [n for n in res if n[1] - n[0] > 0.03]

def mono_fix(notes):
    notes = sorted(notes)
    for i in range(len(notes) - 1):
        if notes[i][1] > notes[i + 1][0]:
            notes[i][1] = notes[i + 1][0]
    return [n for n in notes if n[1] - n[0] > 0.03]

# ---------- write MIDI with tempo map ----------
TPB = 480
BT = 720  # ticks per dotted-quarter beat
def write(tracks, path):
    mf = mido.MidiFile(ticks_per_beat=TPB)
    t0 = mido.MidiTrack(); mf.tracks.append(t0)
    t0.append(mido.MetaMessage('time_signature', numerator=12, denominator=8, time=0))
    prev = 0
    for i in range(len(T) - 1):
        us_per_quarter = int((T[i + 1] - T[i]) / 1.5 * 1e6)
        t0.append(mido.MetaMessage('set_tempo', tempo=us_per_quarter, time=i * BT - prev)); prev = i * BT
    def sec2tick(t):
        return int(round(t2b(t) * BT))
    for ch, (name, prog, notes) in enumerate(tracks):
        tr = mido.MidiTrack(); mf.tracks.append(tr)
        tr.append(mido.MetaMessage('track_name', name=name, time=0))
        tr.append(mido.Message('program_change', program=prog, channel=ch, time=0))
        ev = []
        for a, b, p, v in notes:
            ev.append((sec2tick(a), 1, p, v)); ev.append((sec2tick(b), 0, p, 0))
        ev.sort(key=lambda e: (e[0], e[1]))
        prev = 0
        for tk, on, p, v in ev:
            tr.append(mido.Message('note_on' if on else 'note_off', note=p, velocity=v, channel=ch, time=tk - prev)); prev = tk
    mf.save(path)

# quantization note: grid[0]..: time 0 -> first beat is treated as beat 0 of tempo map but
# offset by one lead-in beat; t2b uses grid indices directly, consistent for quantization.

bass = mono_fix(quantize(bass_notes()))
import sys
PD = int(sys.argv[1]) if len(sys.argv) > 1 else 6
piano = quantize(poly_notes('piano'), 1/3, PD)
guitar = quantize(poly_notes('guitar'), 1/3, PD)
tracks = [('Bajo', 33, bass), ('Piano', 0, piano), ('Guitarra (guia)', 29, guitar)]
names = {'Bajo': 'Dime_bajo', 'Piano': 'Dime_piano', 'Guitarra (guia)': 'Dime_guitarra_guia'}
for t in tracks:
    write([t], f'{D}/{names[t[0]]}.mid')
    print(f'{names[t[0]]}: {len(t[2])} notas')
write(tracks, f'{D}/Dime_todo.mid')

# ---------- check audio: original stem (left) + MIDI synth (right) ----------
def synth(notes):
    pm = pretty_midi.PrettyMIDI(); ins = pretty_midi.Instrument(0)
    ins.notes = [pretty_midi.Note(int(v), int(p), float(a), float(b)) for a, b, p, v in notes]
    pm.instruments.append(ins)
    return pm.synthesize(fs=SR, wave=lambda x: np.sign(np.sin(x)) * 0.3 + np.sin(x) * 0.7)
os.makedirs(f'{D}/comprobacion', exist_ok=True)
for (name, _, notes), s in zip(tracks, ['bass', 'piano', 'guitar']):
    y, _ = librosa.load(f'wav/dime_{s}.wav', sr=SR)
    z = synth(notes)
    n = max(len(y), len(z)); y = np.pad(y, (0, n - len(y))); z = np.pad(z, (0, n - len(z)))
    y = y / (np.abs(y).max() + 1e-9) * 0.8; z = z / (np.abs(z).max() + 1e-9) * 0.8
    sf.write(f'{D}/comprobacion/{names[name]}_original_izq_midi_der.wav', np.stack([y, z], 1), SR)
print('ok')
