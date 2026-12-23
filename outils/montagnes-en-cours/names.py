import pickle,sys,math,collections,shapely.wkb as W,json
for i in sys.argv[1:]:
    la,lo,S,P=pickle.load(open(f'{i}.pkl','rb'));c=math.cos(math.radians(la))*111320;o=collections.defaultdict(lambda:[0,9e9,set()])
    for r in S:
        n=(r['names'] or {}).get('primary')
        if not n or r['class'] not in('path','footway','steps','track','bridleway','cycleway'):continue
        g=[((x-lo)*c,(la-y)*111320) for x,y in W.loads(r['geometry']).coords];q=o[n]
        q[0]+=sum(math.dist(a,b) for a,b in zip(g,g[1:]));q[1]=min(q[1],min(math.hypot(*a) for a in g))
        q[2]|={r['class']}|{x['access_type']+':'+','.join((x['when'] or {}).get('mode') or []) for x in r['access_restrictions'] or []}
    print('##',i,len(S));print('; '.join(f"{n} {v[0]:.0f}m d{v[1]:.0f} {'/'.join(z for z in v[2])}" for n,v in sorted(o.items(),key=lambda x:x[1][1]) if v[1]<3500))
