import sys,re,uuid
sys.path.insert(0,'C:/Users/grupo/AppData/Local/Temp/claude/s/146705259839/scratchpad')
from mezcla_funciones import *
G=re.compile(r'\{[0-9A-F]{8}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{12}\}')
gid=lambda:'{'+str(uuid.uuid4()).upper()+'}'
db=lambda d:10**(d/20)
def js(p,*v): return ['      BYPASS 0 0 0','      <JS %s ""'%p,'        '+' '.join(['%g'%x for x in v]+['-']*(64-len(v))),'      >','      FLOATPOS 0 0 0 0','      FXID '+gid(),'      WAK 0 0']
def make(halo):
    L=open(M+'Dime - Mezcla (v4).rpp','rb').read().decode().split('\r\n')
    def block(n):
        for i,l in enumerate(L):
            if l.startswith('  <TRACK') and L[i+1].strip()[5:].strip('"')==n:
                j=i
                while L[j]!='  >': j+=1
                return i,j
        raise SystemExit(n)
    get=lambda n:L[block(n)[0]:block(n)[1]+1]
    def put(n,X): i,j=block(n); L[i:j+1]=X
    def line(X,a):
        h=[k for k,x in enumerate(X) if x.startswith(a)]; assert len(h)==1,(a,h); return h[0]
    def env(X,pts):
        k=[k for k,x in enumerate(X) if x=='    <VOLENV2']
        if k:
            e=k[0]
            while X[e]!='    >': e+=1
            del X[k[0]:e+1]
        e=line(X,'    MAINSEND')+1
        X[e:e]=['    <VOLENV2','      EGUID '+gid(),'      ACT 1 -1','      VIS 1 1 1','      LANEHEIGHT 0 0','      ARM 0','      DEFSHAPE 0 -1 -1']+['      PT %g %.6f 0'%(a,db(d)) for a,d in pts]+['    >']
    def ed(n,pts): X=get(n); env(X,pts); put(n,X)
    KE=[(0,1.5),(30,-0.5),(37,-0.5),(46,1.5),(61,1.5),(61.7,0),(76,0),(76.7,1.5),(107.2,1.5),(107.8,0),(137.3,0),(138,1.5),(174.6,1.5),(175.2,0),(205.9,0),(206.6,1)]
    ed('Teclado (marimba)',KE); ed('Marimba (eco y color)',KE)
    for n in ('Guitarra','Guitarra (apertura derecha)'): ed(n,[(0,0),(29,-2),(37,-2),(47,0)])
    ed('Voz',[(0,0),(30,0),(30.8,3.5),(34,3.5),(35.5,0.8),(45,1),(61,1)])
    for n in ('Voz (apertura izquierda)','Voz (apertura derecha)'): ed(n,[(0,3),(34,3),(48,0)])
    X=get('Voz intro (cuerpo)'); base=[x for x in X]
    X[line(X,'      LENGTH')]='      LENGTH 62'
    env(X,[(0,0),(34,0),(38,-2),(46,-5),(60,-10),(62,-40)]); put('Voz intro (cuerpo)',X)
    new=[];nn=0
    def clone(name,iid,fx,vol,pan):
        ids={}; Y=[G.sub(lambda m:ids.setdefault(m.group(0),gid()),x) for x in base]
        Y[1]='    NAME "%s"'%name; Y[line(Y,'      IID')]='      IID %d'%iid
        k=[k for k,x in enumerate(Y) if x=='    <FXCHAIN'][0]
        while Y[k]!='    >': k+=1
        Y[k:k]=fx; Y[line(Y,'    VOLPAN')]='    VOLPAN %.6f %.2f -1 -1 1'%(0.512861*db(vol),pan)
        return Y
    new+=clone('Voz intro (ecos)',906,js('sstillwell/rbj4eq',1,-8,1,-5,3,2,1,2)+js('sstillwell/chorus_stereo',20,3,0.3,0.6,-2,-6,0.15,0.25)+js('sstillwell/delay_pong',476,-8,0,0,-120,95,0.25),-1,0)
    sends=[-8]
    if halo:
        new+=clone('Voz intro (halo octava)',907,js('sstillwell/rbj4eq',1,-10,1,-8,2,0,1,-3)+js('pitch/superpitch',0,0,1,80,40,0,-120,1)+js('sstillwell/chorus_stereo',25,4,0.25,0.7,-2,-8,0.2,0.25)+js('sstillwell/delay_pong',238,-7,0,0,-120,100,0.25),1,0)
        sends.append(0)
    n0=len(names(L)); i,j=block('Reverb'); a=max(q for q in range(i,j) if L[q].startswith('    AUXRECV'))
    L[a+1:a+1]=["    AUXRECV %d 0 %.6f 0 0 0 0 0 0 -1:U 0 -1 ''"%(n0+q,db(d)) for q,d in enumerate(sends)]
    e=[i for i,l in enumerate(L) if l.startswith('  <TRACK')][-1]
    while L[e]!='  >': e+=1
    L[e+1:e+1]=new
    return '\r\n'.join(L)
def out(t,path,ren):
    t,n=re.subn(r'(?m)^  RENDER_FILE .*?(?=\r)',lambda m:'  RENDER_FILE "'+ren.replace('/','\\')+'"',t); assert n==1
    open(path,'wb').write(t.encode())
if __name__=='__main__':
    for tag,h in (('E',False),('H',True)):
        t=make(h); out(t,S+'v4_%s.rpp'%tag,S+'v4_%s.wav'%tag)
        # voz directa frente a banda (sin ecos/halo), y solo la fantasia
        if not h: split(t.replace('NAME "Voz intro (ecos)"','NAME "Voz intro (ecos)"\r\n    X_ 0') if 0 else t,'Evoz',True); split(t,'Eban',False)
        else:
            f=t.replace('NAME "Voz intro (ecos)"','NAME "Fx ecos"').replace('NAME "Voz intro (halo octava)"','NAME "Fx halo"')
            split(f,'Hfx',False)
            L=open(S+'v4_Hfx.rpp','rb').read().decode().split('\r\n'); cur=None
            for i,l in enumerate(L):
                if l.startswith('  <TRACK'): cur=L[i+1].strip()[5:].strip('"')
                if cur and l.startswith('    MUTESOLO') and not cur.startswith('Fx') : L[i]='    MUTESOLO 1 0 0'
            open(S+'v4_Hfx.rpp','wb').write('\r\n'.join(L).encode())
