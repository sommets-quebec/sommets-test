import pickle,sys,re,heapq,collections,shapely.wkb as W
from geo import *
OK={'rougemont':r'^Sentier de la cidrerie','bellevue':r'^(Sentier 2a?|Bain de forêt|Sentier des Petites Pattes|Boucle du sommet|Piste 1|Piste 3a?|Chemin jaune)$','gleason':r'^Sentier ','stjoseph':r"^(Le Cap Ferré|Le Monti|Le Taguine|Les Rescapés Est|L'Éperlan|Chikanki|Le Mont Carleton|Sentier Bastien)$",
'loupgarou':r'^(?!.*hiver)(.*\((Rando|Hike)\)|Sentier à Georges)$','corbeau':r"^(Sentier |Boucle )",'morissette':r'^Sentier ','gregoire':r'.','orignal':r'.'}
HK=('path','footway','steps','track','bridleway','cycleway');RD=('service','residential','unclassified','tertiary','secondary','primary','living_street')
def bil(h,x,z,half=5):
    n=h.shape[0];u=np.clip((np.asarray(x,float)+half*1000)/(2000*half)*(n-1),0,n-1.001);v=np.clip((np.asarray(z,float)+half*1000)/(2000*half)*(n-1),0,n-1.001);i=u.astype(int);j=v.astype(int);a=u-i;b=v-j
    return (h[j,i]*(1-a)+h[j,i+1]*a)*(1-b)+(h[j+1,i]*(1-a)+h[j+1,i+1]*a)*b
ln=lambda f:float(np.hypot(*np.diff(f,axis=0).T).sum())
def prof(h,f):
    L=np.r_[0,np.cumsum(np.hypot(*np.diff(f,axis=0).T))];Q=np.linspace(0,L[-1],max(2,int(L[-1]/50)+1));e=bil(h,np.interp(Q,L,f[:,0]),np.interp(Q,L,f[:,1]))
    if len(e)>2:e=np.convolve(np.pad(e,1,mode='edge'),np.ones(3)/3,'valid')
    d=np.diff(e);st=Q[1];w=max(1,round(150/st));ms=max([abs(e[k+w]-e[k])/(st*w)*100 for k in range(len(e)-w)] or [0]) if L[-1]>=150 else 0
    q=np.linspace(0,L[-1],81);p=bil(h,np.interp(q,L,f[:,0]),np.interp(q,L,f[:,1]));return float(d.clip(0).sum()),float((-d).clip(0).sum()),ms,p,e
def clip(f):   # garde les morceaux dans le carré de 5 km
    o=[];c=[]
    for a in f:
        if abs(a[0])<=5000 and abs(a[1])<=5000:c.append(a)
        else:
            if len(c)>1:o.append(c)
            c=[]
    if len(c)>1:o.append(c)
    return o
def simp(f):
    from shapely.geometry import LineString
    return np.round(np.array(LineString(f).simplify(4).coords)).astype(int)
def join(S):   # recolle bout à bout les tronçons d'un même nom
    S=[list(map(tuple,s)) for s in S];ch=True
    key=lambda p:(round(p[0]),round(p[1]))
    while ch:
        ch=False;deg=collections.defaultdict(list)
        for i,s in enumerate(S):deg[key(s[0])].append(i);deg[key(s[-1])].append(i)
        for k,v in deg.items():
            if len(v)==2 and v[0]!=v[1]:
                a,b=S[v[0]],S[v[1]]
                if key(a[0])==k:a=a[::-1]
                if key(b[-1])==k:b=b[::-1]
                S=[s for i,s in enumerate(S) if i not in v]+[a+b[1:]];ch=True;break
    return S
def build(i,la,lo,S,P):
    c=math.cos(math.radians(la))*111320;h=np.round(grid(la,lo,5,160,12));N=collections.defaultdict(list);X=[];M=collections.defaultdict(list);G=collections.defaultdict(list);road=set();rx=re.compile(OK[i])
    kk=lambda p:(round(p[0]),round(p[1]))
    for r in S:
        cl=r['class']
        if cl not in HK+RD:continue
        g=[((x-lo)*c,(la-y)*111320) for x,y in W.loads(r['geometry']).coords];n=(r['names'] or {}).get('primary');A=r['access_restrictions'] or []
        nofoot=any(a['access_type']=='denied' and 'foot' in ((a['when'] or {}).get('mode') or []) for a in A);priv=any(a['access_type']=='denied' and not ((a['when'] or {}).get('mode') or (a['when'] or {}).get('heading') or (a['when'] or {}).get('using')) for a in A)
        if cl in RD:road|={kk(p) for p in g};continue
        ck=clip(g)
        # réseau piéton pour l'accès le plus court : seulement les sentiers retenus et les liens sans nom non interdits
        if not nofoot and not priv and (not n or rx.match(n)):
            for s in ck:
                for a,b in zip(s,s[1:]):
                    d=math.dist(a,b);G[kk(a)].append((kk(b),d,n));G[kk(b)].append((kk(a),d,n))
        if n and rx.match(n) and not nofoot:
            N[n]+=ck
            if ck:M[n].append((r,A))
        else:X+=ck
    T=[];meta={}
    for n,ss in N.items():
        ss=join(ss);ss=[s for s in ss if len(s)>1]
        if not ss:continue
        F=[simp(s) for s in ss];km=sum(map(ln,map(np.array,ss)))/1000
        if km<.1:continue
        R=[prof(h,np.array(s)) for s in ss];b=max(range(len(ss)),key=lambda k:ln(np.array(ss[k])));p=R[b][3];ms=max(r[2] for r in R);up=dn=0
        for r in R:u,d=(r[0],r[1]) if r[4][-1]>=r[4][0] else (r[1],r[0]);up+=u;dn+=d
        if p[-1]<p[0]:p=p[::-1]
        ids=[];src=[]
        for r,_ in M[n]:
            for s in r['sources']:
                if s['dataset']=='OpenStreetMap':ids.append(s['record_id'].split('@')[0]);src.append(s['update_time'][:10])
        ids=list(dict.fromkeys(ids));loop=len(ss)==1 and math.dist(ss[0][0],ss[0][-1])<30 and km>.4
        t={'n':n.replace(' (Rando)','').replace(' (Hike)',''),'km':round(km,2),'lo':round(min(r[3].min() for r in R)),'hi':round(max(r[3].max() for r in R)),'up':round(up),'dn':round(dn),'ms':round(ms),'mk':round(ln(np.array(ss[b]))/1000,2),'p':[int(math.floor(v)) for v in p],'o':ids[:6],'c':'trail','s':[f.ravel().tolist() for f in F]}
        if loop:t['b']=1
        T.append((t,ss,n));fl=lambda q:sum(1 for r,_ in M[n] for z in (r['road_flags'] or []) if q in (z['values'] or []))
        AA=[(a['access_type'],m) for _,A in M[n] for a in A for m in ((a['when'] or {}).get('mode') or [])];rs=[]
        if ('denied','bicycle') in AA:rs.append('nobike')
        if ('designated','foot') in AA:rs.append('designated')
        meta[n]={'u':max(src),'o':min(src),'n':len(ids),'r':rs,'s':sorted({z['value'] for r,_ in M[n] for z in (r['road_surface'] or []) if z['value']}),'b':fl('is_bridge'),'st':sum(r['class']=='steps' for r,_ in M[n]),'ab':fl('is_abandoned')}
    T.sort(key=lambda x:(min(math.hypot(*p) for s in x[1] for p in s)>150,-x[0]['km']))
    top=[k for k,(t,ss,n) in enumerate(T) if min(math.hypot(*p) for s in ss for p in s)<=120]
    # points
    pk=[];seen=[]
    K={'parking':'parking','viewpoint':'view','camp_site':'camp','waterfall':'fall','wilderness_hut':'hut','shelter':'shelter'}
    for q in P:
        k=K.get(q['class']);
        if not k:continue
        b=q['bbox'];x=((b['xmin']+b['xmax'])/2-lo)*c;z=(la-(b['ymin']+b['ymax'])/2)*111320
        if abs(x)>5000 or abs(z)>5000 or any(a==k and math.dist((x,z),(u,v))<60 for a,u,v in seen):continue
        if k=='parking' and T and min(math.dist((x,z),p) for t,ss,n in T for s in ss for p in s)>600:continue
        seen.append((k,x,z));nm=(q['names'] or {}).get('primary');pk.append([k,round(x),round(z)]+([nm] if nm else []))
    # accès le plus court : Dijkstra depuis le nœud de sentier le plus près du sommet jusqu'à une route ou un stationnement
    acc=None;st=min(G,key=lambda p:math.hypot(*p)) if G else None
    if st and math.hypot(*st)<=150:
        D={st:0};pv={};H=[(0,st)];PK=[(a[1],a[2]) for a in pk if a[0]=='parking']
        while H:
            d,a=heapq.heappop(H)
            if d>D[a]:continue
            if d>150 and (a in road or any(math.dist(a,q)<70 for q in PK)):
                path=[a];nm=collections.Counter()
                while a!=st:b,w,n=pv[a];nm[n]+=w;a=b;path.append(a)
                f=np.array(path,float);u,dd,ms,_,_=prof(h,f);bn=next((n for n,_ in nm.most_common() if n),None);k=next((k for k,x in enumerate(T) if x[2]==bn),None)
                acc=[k,round(d/1000,1),round(u,-1),round(dd,-1),int(path[0][0]),int(path[0][1])];break
            for b,w,n in G[a]:
                if d+w<D.get(b,9e9):D[b]=d+w;pv[b]=(a,w,n);heapq.heappush(H,(d+w,b))
    return h,T,meta,top,pk,X,acc,round(math.hypot(*st)) if st else None
if __name__=='__main__':
    for i in sys.argv[1:]:
        la,lo,S,P=pickle.load(open(f'{i}.pkl','rb'));h,T,meta,top,pk,X,acc,ds=build(i,la,lo,S,P)
        print('##',i,'dem',int(bil(h,0,0)),'max',int(h[72:88,72:88].max()),'x',len(X),'top',top,'acc',acc,'sentier à',ds,'m du sommet',collections.Counter(p[0] for p in pk))
        for k,(t,ss,n) in enumerate(T):print('  ',k,t['n'],t['km'],'mk',t['mk'],'+%d -%d ms%d lo%d hi%d'%(t['up'],t['dn'],t['ms'],t['lo'],t['hi']),len(t['s']),'boucle' if t.get('b') else '',meta[n]['r'],meta[n]['s'])
