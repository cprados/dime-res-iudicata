import re
D='C:/Users/grupo/OneDrive/Escritorio/Dime/Mezcla/'
L=open(D+'Dime - Mezcla (v5 ecos).rpp','rb').read().decode().split('\r\n')
T=[i for i,l in enumerate(L) if l.startswith('  <TRACK')]
i=T[-1]; assert 'Voz intro (ecos)' in L[i+1]
e=i
while L[e]!='  >': e+=1
del L[i:e+1]
k=[q for q,l in enumerate(L) if l.startswith('    AUXRECV %d '%(len(T)-1))]; assert len(k)==1; del L[k[0]]
k=[q for q,l in enumerate(L) if l.startswith('  RENDER_FILE')]; assert len(k)==1
L[k[0]]='  RENDER_FILE "'+(D+'Dime (remaster 2026) v6.wav').replace('/','\\')+'"'
open(D+'Dime - Mezcla (v6).rpp','xb').write('\r\n'.join(L).encode())
