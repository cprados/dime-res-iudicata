import re
D='C:/Users/grupo/OneDrive/Escritorio/Dime/Mezcla/'
t=open(D+'Dime - Mezcla (v6).rpp','rb').read().decode()
o='3_Voz_sin_reverb\\1_1_09 Dime (CD)_(Vocals)_(No Reverb).wav'; print('pistas de voz:',t.count(o)); t=t.replace(o,'3_Voz_sin_reverb\\Voz_coros_afinados.wav')
t,n=re.subn(r'(?m)^  RENDER_FILE .*?(?=\r)',lambda m:'  RENDER_FILE "'+(D+'Dime (remaster 2026) v7.wav').replace('/','\\')+'"',t); assert n==1
open(D+'Dime - Mezcla (v7).rpp','xb').write(t.encode())
