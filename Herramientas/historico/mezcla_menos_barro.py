import uuid,sys,os
P="C:/Users/grupo/OneDrive/Escritorio/Dime/03_Proyectos_Reaper/"; src=open(P+"Dime_bajo_corregido.rpp","rb").read().decode("utf-8"); D=" ".join
def js(name,vals): 
    v=vals.split(); return "      BYPASS 0 0 0\r\n      <JS %s \"\"\r\n        %s\r\n      >\r\n      FLOATPOS 0 0 0 0\r\n      FXID {%s}\r\n      WAK 0 0\r\n"%(name," ".join(v+["-"]*(64-len(v))),str(uuid.uuid4()).upper())
def mk(out,b160,b250,echo,rev):
    t=src
    def rep(a,b):
        nonlocal t; assert t.count(a)==1,(a,t.count(a)); t=t.replace(a,b)
    rep("        3 3 2 0 2 2 1 3.5 -","        3 %s 2 %s 2 2 1 3.5 -"%(b160,b250))
    def ins(track,f):          # cortagraves en primer lugar de la cadena
        nonlocal t
        i=t.index("    NAME "+track+"\r\n"); j=t.index("      BYPASS 0 0 0\r\n",t.index("    <FXCHAIN",i)); assert t.find("\r\n  >\r\n",i)>j
        t=t[:j]+js("sstillwell/hpflpf","%d 20000 0"%f)+t[j:]
    ins('"Marimba (eco y color)"',echo); ins("Reverb",rev)
    rep("Dime_bajo_corregido.wav","Dime_menos_barro.wav")
    assert not os.path.exists(P+out); open(P+out,"wb").write(t.encode("utf-8")); print(out)
mk("_prueba_A.rpp",0,-2.5,300,250); mk("_prueba_B.rpp",-1,-4,300,250)
