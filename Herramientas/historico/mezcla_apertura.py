import re,uuid
M='C:/Users/grupo/OneDrive/Escritorio/Dime/Mezcla/'; S='C:/Users/grupo/AppData/Local/Temp/claude/s/146705259839/scratchpad/'
raw=open(M+'Dime - Mezcla.rpp','rb').read().decode('utf-8'); nl='\r\n' if '\r\n' in raw else '\n'
G=re.compile(r'\{[0-9A-F]{8}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{12}\}')
db=lambda d:10**(d/20)
def make(tag,gpan,gdb,mpan,vdb,rv):
    L=raw.split(nl)
    def block(name):
        for i,l in enumerate(L):
            if l.startswith('  <TRACK') and L[i+1].strip()[5:].strip('"')==name:
                j=i
                while L[j]!='  >': j+=1
                return i,j
        raise SystemExit(name)
    def line(i,j,a):
        h=[k for k in range(i,j) if L[k].startswith(a)]; assert len(h)==1,(a,h); return h[0]
    def clone(src,name,vol,pan,delay,iid):
        i,j=block(src); ids={}
        g=[G.sub(lambda m:ids.setdefault(m.group(0),'{'+str(uuid.uuid4()).upper()+'}'),x) for x in L[i:j+1]]
        for k,x in enumerate(g):
            if x.startswith('    NAME '): g[k]='    NAME "%s"'%name
            elif x.startswith('    VOLPAN'): g[k]='    VOLPAN %.6f %.2f -1 -1 1'%(vol,pan)
            elif x.startswith('      POSITION'): g[k]='      POSITION %.6f'%(float(x.split()[1])+delay)
            elif x.startswith('      CHANMODE'): g[k]='      CHANMODE 2'
            elif x.startswith('      IID'): g[k]='      IID %d'%iid
        return g
    new=clone('Guitarra','Guitarra (apertura derecha)',0.408571*db(gdb),0.9,0.022,901)
    new+=clone('Voz','Voz (apertura izquierda)',0.512861*db(vdb),-1,0.013,902)
    new+=clone('Voz','Voz (apertura derecha)',0.512861*db(vdb),1,0.021,903)
    i,j=block('Teclado (marimba)'); L[line(i,j,'    VOLPAN')]='    VOLPAN 0.36050894125466 %.2f -1 -1 1'%mpan
    i,j=block('Guitarra'); L[line(i,j,'    VOLPAN')]='    VOLPAN 0.408571 %.2f -1 -1 1'%gpan
    i,j=block('Reverb')
    L[line(i,j,'    AUXRECV 0 ')]="    AUXRECV 0 0 %.6f 0 0 0 0 0 0 -1:U 0 -1 ''"%(0.251189*db(rv))
    k=line(i,j,'    AUXRECV 2 '); L[k]="    AUXRECV 2 0 0.177828 0 0 0 0 0 0 -1:U 0 -1 ''"
    L.insert(k+1,"    AUXRECV 3 0 0.125893 0 0 0 0 0 0 -1:U 0 -1 ''")
    i,j=block('Reverb'); L[j+1:j+1]=new
    k=[k for k,x in enumerate(L) if x.startswith('  RENDER_FILE')][0]
    L[k]='  RENDER_FILE "%s"'%(S+'w_%s.wav'%tag).replace('/','\\')
    open(S+'w_%s.rpp'%tag,'wb').write(nl.join(L).encode('utf-8'))
make('A',-0.3,-1,0.5,-14,1.5)
make('B',-0.6,1.5,0.65,-10,2.5)
