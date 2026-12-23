import sys;sys.path.insert(0,'/tmp/w/bld')
from ov import *
import math,pickle,collections,shapely.wkb as W
C={'rougemont':(45.47509,-73.0724),'bellevue':(45.37963,-71.91306),'arthabaska':(46.03739,-71.90165),'gleason':(45.92661,-71.95037),'stjoseph':(48.13434,-66.11601),'loupgarou':(45.94371,-74.20978),'corbeau':(46.21486,-74.01174),'morissette':(46.2235,-76.0962),'gregoire':(45.35632,-73.1482),'orignal':(46.4114,-70.5945)}
def job(a):
    i,(la,lo)=a;dl=5/111.32;dL=dl/math.cos(math.radians(la));B=(lo-dL,la-dl,lo+dL,la+dl)
    t=read('transportation','segment',B,['id','class','subclass','names','bbox','geometry','sources','road_surface','access_restrictions','road_flags'],lambda t:t.filter(pc.equal(pc.if_else(pc.is_null(t['class']),'',t['class']),t['class'])))
    P=[]
    for th,ty in (('base','infrastructure'),('base','land_use'),('base','water'),('base','land')):
        k=pa.array(['parking','viewpoint','camp_site','waterfall','wilderness_hut','alpine_hut','shelter','peak'])
        try:q=read(th,ty,B,['class','names','bbox','geometry'],lambda t:t.filter(pc.is_in(t['class'],k)))
        except Exception as e:print(i,ty,e);continue
        P+=q.to_pylist() if q else []
    pickle.dump((la,lo,t.to_pylist(),P),open(f'/tmp/w/bld/{i}.pkl','wb'))
    n=collections.Counter((r['names'] or {}).get('primary') for r in t.to_pylist() if r['class'] in('path','footway','steps','track','bridleway','cycleway'))
    return i,collections.Counter(t['class'].to_pylist()).most_common(9),collections.Counter(p['class'] for p in P),[f'{k}×{v}' for k,v in n.items() if k][:60]
if __name__=='__main__':
    with cf.ThreadPoolExecutor(1) as e:
        for r in e.map(job,[(k,v) for k,v in C.items() if len(sys.argv)<2 or k in sys.argv[1:]]):print(*r,sep='\n  ')
