import os,re,shutil,csv
R='C:/Users/grupo/OneDrive/Escritorio/Dime/'; S='C:/Users/grupo/AppData/Local/Temp/claude/s/146705259839/scratchpad/'
P='02_Pistas_separadas/'; X='_Para_borrar/'
W='Separacion_WAV/'
mv={
'CD/09 Dime (CD).wav':'01_Originales/Dime_CD.wav','09 Dime.mp3':'01_Originales/Dime_MP3.mp3','Dime.doc':'01_Originales/Dime_letra_y_acordes.doc',
W+'3_Voz_sin_reverb/1_1_09 Dime (CD)_(Vocals)_(No Reverb).wav':P+'Voz_sin_reverb.wav',
W+'3_Voz_sin_reverb/Voz_coros_afinados.wav':P+'Voz_sin_reverb_coros_afinados.wav',
W+'1_Instrumentos/1_09 Dime (CD)_(Guitar).wav':P+'Guitarra.wav',W+'1_Instrumentos/1_09 Dime (CD)_(Bass).wav':P+'Bajo.wav',
W+'7_Teclados_xlance/1_09 Dime (CD)_(Keys).wav':P+'Marimba.wav',W+'7_Teclados_xlance/Intro_v8_MP3_instrum_brillo.wav':P+'Intro_teclado.wav',
W+'9_Bateria_MP3_sincronizada.wav':P+'Bateria_sincronizada.wav',
W+'1_09 Dime (CD)_(Vocals).wav':P+'Material_de_apoyo/Voz_con_reverb.wav',
'Mezcla/Golpes_bombo.mid':'Recursos/MIDI/Golpes_bombo.mid','Mezcla/Golpes_caja.mid':'Recursos/MIDI/Golpes_caja.mid','Samples':'Recursos/Samples_bateria'}
for k in 'bass drums guitar instrum other piano vocals'.split(): mv[f'09-dime_bs6stem_mt_0_{k}.mp3']=P+'Material_de_apoyo/mvsep_'+dict(bass='bajo',drums='bateria',guitar='guitarra',instrum='instrumental',other='otros',piano='piano',vocals='voz')[k]+'.mp3'
V={'v2':('','v2_brillo'),'v3 abierta':(' (abierta)','v3_abierta'),'v4':(' (v4)','v4_marimba'),'v6':(' (v6)','v6_transicion_intro'),'v7':(' (v7)','v7_coros_afinados')}
for v,(p,n) in V.items():
    for e in ('wav','mp3'): mv[f'Mezcla/Dime (remaster 2026) {v}.{e}']=f'04_Canciones/Dime_{n}.{e}'
    mv[f'Mezcla/Dime - Mezcla{p}.rpp']=f'03_Proyectos_Reaper/Dime_{n}.rpp'
for a in mv: assert os.path.exists(R+a),a
log=[]
def go(a,b):
    assert not os.path.exists(R+b),b; os.makedirs(os.path.dirname(R+b),exist_ok=True); os.rename(R+a,R+b); log.append((a,b))
for a,b in mv.items(): go(a,b)
# lo que queda suelto, a _Para_borrar conservando su ruta
for a in ('Mezcla','Separacion_WAV','CD','MIDI','MIDI_v2','MIDI_v3'): go(a,X+a)
for d,_,_ in list(os.walk(R+X,topdown=False)):
    if not os.listdir(d): os.rmdir(d)
for i,(t,n) in enumerate((('tm1','1m44'),('tm','1m58'),('tm3','2m09'))): os.makedirs(R+P+'Material_de_apoyo',exist_ok=True); shutil.copy2(S+f'kar/1_{t}_(Vocals).wav',R+P+f'Material_de_apoyo/Estribillo2_voz_principal_desde_{n}.wav')
# rutas de los proyectos -> relativas
old={(R+a).replace('/','\\'):'..\\'+b.replace('/','\\') for a,b in mv.items()}
for v,(p,n) in V.items():
    f=R+f'03_Proyectos_Reaper/Dime_{n}.rpp'; shutil.copy2(f,S+f'run/orig_{n}.rpp'); t=open(f,'rb').read().decode()
    for a,b in old.items(): t=t.replace('"'+a+'"','"'+b+'"')
    t=re.sub(r'\r*\n','\r\n',t); open(f,'wb').write(t.encode())
    left=[m for m in re.findall(r'FILE "([^"]*)"',t)]; print(n,sorted(set(left)))
    for m in set(left):
        if not m.startswith('..') or not os.path.exists(R+'03_Proyectos_Reaper/'+m.replace('\\','/')): print('   !! ',m)
csv.writer(open(S+'run/movimientos.csv','w',newline='',encoding='utf-8')).writerows(log)
