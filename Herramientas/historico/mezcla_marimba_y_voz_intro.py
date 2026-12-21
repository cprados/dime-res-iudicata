import re,uuid
M='C:/Users/grupo/OneDrive/Escritorio/Dime/Mezcla/'; S='C:/Users/grupo/AppData/Local/Temp/claude/s/146705259839/scratchpad/'
raw=re.sub(r'\r*\n','\r\n',open(M+'Dime - Mezcla (abierta).rpp','rb').read().decode('utf-8')); nl='\r\n'
G=re.compile(r'\{[0-9A-F]{8}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{12}\}')
gid=lambda:'{'+str(uuid.uuid4()).upper()+'}'
db=lambda d:10**(d/20)
def js(p,*v):
    return ['      BYPASS 0 0 0','      <JS %s ""'%p,'        '+' '.join(['%g'%x for x in v]+['-']*(64-len(v))),'      >','      FLOATPOS 0 0 0 0','      FXID '+gid(),'      WAK 0 0']
def env(pts):
    return ['    <VOLENV2','      EGUID '+gid(),'      ACT 1 -1','      VIS 1 1 1','      LANEHEIGHT 0 0','      ARM 0','      DEFSHAPE 0 -1 -1']+['      PT %g %.6f 0'%(t,db(d)) for t,d in pts]+['    >']
def make(tag,mar,col,voc,syn,out=None):
    L=raw.split(nl)
    T=lambda:[i for i,l in enumerate(L) if l.startswith('  <TRACK')]
    def block(name):
        for i in T():
            if L[i+1].strip()[5:].strip('"')==name:
                j=i
                while L[j]!='  >': j+=1
                return i,j
        raise SystemExit(name)
    def line(X,a,i=0,j=None):
        h=[k for k in range(i,j or len(X)) if X[k].startswith(a)]; assert len(h)==1,(a,h); return h[0]
    def addfx(X,fx):
        k=[k for k,x in enumerate(X) if x=='    <FXCHAIN']
        if k:
            e=k[0]
            while X[e]!='    >': e+=1
            X[e:e]=fx
        else:
            e=line(X,'    MAINSEND')+1; X[e:e]=['    <FXCHAIN','      SHOW 0','      LASTSEL 0','      DOCKED 0']+fx+['    >']
        for q,x in enumerate(X):
            if x.startswith('    FX 0'): X[q]='    FX 1'
    def addenv(X,pts):
        assert not any('<VOLENV2' in x for x in X); e=line(X,'    MAINSEND')+1; X[e:e]=env(pts)
    def setv(X,vol,pan): X[line(X,'    VOLPAN')]='    VOLPAN %.6f %.2f -1 -1 1'%(vol,pan)
    def get(n): i,j=block(n); return L[i:j+1]
    def put(n,X): i,j=block(n); L[i:j+1]=X
    def clone(n,name,iid):
        ids={}; X=[G.sub(lambda m:ids.setdefault(m.group(0),gid()),x) for x in get(n)]
        X[1]='    NAME "%s"'%name
        X[line(X,'      IID')]='      IID %d'%iid
        return X
    KE=[(0,1.5),(61,1.5),(61.7,0),(76,0),(76.7,1.5),(107.2,1.5),(107.8,0),(137.3,0),(138,1.5),(174.6,1.5),(175.2,0),(205.9,0),(206.6,1)]
    # marimba: calor (315), madera (1.2k), golpe (3.2k) + saturacion suave
    kc=clone('Teclado (marimba)','Marimba (eco y color)',904)
    k=get('Teclado (marimba)')
    addfx(k,js('sstillwell/rbj4eq',3,3,2,0,2,2,1,3.5)+js('utility/volume',4,0)+js('loser/Saturation',60))
    setv(k,0.360509*db(-5.3+mar),0.4); addenv(k,KE); put('Teclado (marimba)',k)
    addfx(kc,js('sstillwell/rbj4eq',2,-6,2,0,2,2,1,4)+js('sstillwell/chorus_stereo',18,2,0.4,0.5,-3,-3,0.1,0.25)+js('sstillwell/delay_pong',318,-11,0,0,-120,90,0.25))
    setv(kc,0.360509*db(col),-0.15); addenv(kc,KE)
    # voz de la intro: copia paralela con cuerpo
    v=clone('Voz','Voz intro (cuerpo)',905)
    p=float(v[line(v,'      POSITION')].split()[1]); print('voz pos',p,v[line(v,'      SOFFS')])
    v[line(v,'      LENGTH')]='      LENGTH %g'%(30.4-p)
    v[line(v,'      FADEOUT')]='      FADEOUT 1 0.8 0 1 0 0 0 1 0 0 1 0 0'
    addfx(v,js('sstillwell/rbj4eq',3,5,2,4,2,3,1,-1)+js('sstillwell/1175',-26,5,4,200,200,100)+js('loser/Saturation',50))
    setv(v,0.512861*db(voc),0)
    s=get('Intro (sintetizador)'); addfx(s,js('sstillwell/rbj4eq',3,4,2,3,2,2,1,0)); setv(s,0.647541*db(syn),0); put('Intro (sintetizador)',s)
    for n in ('Voz (apertura izquierda)','Voz (apertura derecha)'):
        x=get(n); addenv(x,[(0,5),(30,5),(30.8,0)]); put(n,x)
    n0=len(T()); i,j=block('Reverb'); a=max(q for q in range(i,j) if L[q].startswith('    AUXRECV'))
    L[a+1:a+1]=["    AUXRECV %d 0 %.6f 0 0 0 0 0 0 -1:U 0 -1 ''"%(n0+q,db(d)) for q,d in ((0,-10),(1,-7))]
    e=len(L)-1
    while L[e]!='  >': e-=1
    # ultimo bloque de pista
    i=T()[-1]; e=i
    while L[e]!='  >': e+=1
    L[e+1:e+1]=kc+v
    q=line(L,'  RENDER_FILE'); L[q]='  RENDER_FILE "%s"'%(S+'v4_%s.wav'%tag).replace('/','\\')
    open(S+'v4_%s.rpp'%tag,'wb').write(nl.join(L).encode('utf-8'))
if __name__=='__main__':
    make('A',3,-6,-3,1.5)
    make('B',5,-3,0,2.5)
