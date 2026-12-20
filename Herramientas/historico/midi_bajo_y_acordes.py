import sys
exec(open('build3.py',encoding='utf-8').read().split("bass = mono_fix")[0])   # helpers: T, t2b, b2t, q, quantize, mono_fix, write
import collections

def bass_notes2():
    y, _ = librosa.load('wav/dime_bass.wav', sr=SR)
    S = np.abs(librosa.stft(y, hop_length=128, n_fft=4096)); f = librosa.fft_frequencies(sr=SR, n_fft=4096)
    env = librosa.onset.onset_strength(S=librosa.amplitude_to_db(S[f < 250]), sr=SR, hop_length=128)
    on = librosa.onset.onset_detect(onset_envelope=env, sr=SR, hop_length=128, units='time', delta=0.05, backtrack=True)
    hop = 256
    f0, voiced, _ = librosa.pyin(y, fmin=27, fmax=300, sr=SR, hop_length=hop, frame_length=4096)
    rms = librosa.feature.rms(y=y, hop_length=hop, frame_length=4096)[0]
    times = librosa.times_like(f0, sr=SR, hop_length=hop)
    thr = 0.1 * np.percentile(rms, 95)
    notes = []
    bounds = list(on) + [len(y) / SR]
    for a, b in zip(bounds[:-1], bounds[1:]):
        m = (times >= a + 0.015) & (times < b)
        v = voiced[m] & (rms[m] > thr)
        if v.sum() < 2:
            continue
        pitch = int(np.round(np.median(librosa.hz_to_midi(f0[m][v]))))
        if pitch < 23: pitch += 12   # below low B: octave error
        idx = np.where(m)[0][v]
        end = times[idx[-1]] + hop / SR
        vel = int(np.clip(50 + 77 * rms[m].max() / rms.max(), 50, 127))
        notes.append([a, end, pitch, vel])
    return notes

TEMPL = {}
NAMES = ['C','C#','D','D#','E','F','F#','G','G#','A','A#','B']
for r in range(12):
    for kind, iv, w in [('', (0, 4, 7), [1, .8, .9]), ('m', (0, 3, 7), [1, .8, .9]), ('7', (0, 4, 7, 10), [1, .8, .8, .7]), ('dim', (0, 3, 6), [1, .8, .9])]:
        v = np.zeros(12); v[[(r + i) % 12 for i in iv]] = w; TEMPL[(r, kind)] = v / np.linalg.norm(v)

def piano_chords():
    y, _ = librosa.load('wav/dime_piano.wav', sr=SR)
    hop = 512
    C = librosa.feature.chroma_cqt(y=y, sr=SR, hop_length=hop, bins_per_octave=36)
    rms = librosa.feature.rms(y=y, hop_length=hop)[0]
    ft = librosa.times_like(rms, sr=SR, hop_length=hop)
    nb = int(np.floor(t2b(ft[-1])))
    keys = list(TEMPL); M = np.array([TEMPL[k] for k in keys])
    lab = []
    for k in range(nb):
        a, b = b2t(k), b2t(k + 1); m = (ft >= a) & (ft < b)
        if m.sum() == 0 or rms[m].mean() < 0.15 * np.percentile(rms, 90):
            lab.append(None); continue
        c = (C[:, m] * rms[m]).sum(1); c = c / (np.linalg.norm(c) + 1e-9)
        s = M @ c; lab.append(keys[int(s.argmax())] if s.max() > 0.6 else None)
    # smooth: a chord lasting a single beat between two equal ones is replaced
    for i in range(1, len(lab) - 1):
        if lab[i - 1] == lab[i + 1] and lab[i] != lab[i - 1]:
            lab[i] = lab[i - 1]
    notes = []; seq = []
    i = 0
    while i < len(lab):
        j = i
        while j + 1 < len(lab) and lab[j + 1] == lab[i] and (j + 1) % 4 != 0:  # restrike on each bar
            j += 1
        if lab[i] is not None:
            r, kind = lab[i]
            root = 48 + r if r <= 6 else 36 + r          # root between F#2 and F#3
            iv = {'': (4, 7, 12), 'm': (3, 7, 12), '7': (4, 7, 10), 'dim': (3, 6, 12)}[kind]
            ch = [root] + [60 + (r + x) % 12 for x in iv]
            ch = sorted(set(p if p >= 55 else p + 12 for p in ch[1:])) + [root]
            for p in ch:
                notes.append([b2t(i), b2t(j + 1) - 0.02, p, 80 if p != root else 85])
            seq.append(f'{NAMES[r]}{kind}')
        i = j + 1
    return notes, seq

bass = mono_fix(quantize(bass_notes2(), 1/3, 3))
piano, seq = piano_chords()
guitar = quantize(poly_notes('guitar'), 1/3, 6)
tracks = [('Bajo', 33, bass), ('Piano (acordes)', 0, piano), ('Guitarra (guia)', 29, guitar)]
names = {'Bajo': 'Dime_bajo', 'Piano (acordes)': 'Dime_piano_acordes', 'Guitarra (guia)': 'Dime_guitarra_guia'}
for t in tracks[:2]:
    write([t], f'{D}/{names[t[0]]}.mid'); print(f'{names[t[0]]}: {len(t[2])} notas')
write(tracks, f'{D}/Dime_todo.mid')
p = [n[2] for n in bass]
print('bajo rango', pretty_midi.note_number_to_name(min(p)), '-', pretty_midi.note_number_to_name(max(p)),
      ' notas en cuerda Si:', sum(x < 28 for x in p), 'de', len(p))
print('acordes más usados', collections.Counter(seq).most_common(8))
print('primeros acordes', ' '.join(seq[:24]))
