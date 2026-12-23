import sys,os,re,urllib.request,concurrent.futures as cf
os.environ['CURL_CA_BUNDLE']=os.path.expanduser('~/.ccr/ca-bundle.crt');os.environ['GDAL_DISABLE_READDIR_ON_OPEN']='EMPTY_DIR'
sys.path.insert(0,'/tmp/w/bld')
from geo import *
import json,rasterio
DZ=int(os.environ.get('DZ','0'))
from rasterio.warp import transform
B='https://sentinel-cogs.s3.us-west-2.amazonaws.com/'
def mgrs(la,lo,dz=0):
    z=int((lo+180)/6)+1+dz;e,n=[v[0] for v in transform('EPSG:4326',f'EPSG:326{z}',[lo],[la])]
    band='CDEFGHJKLMNPQRSTUVWX'[int((la+80)/8)];o=[]
    for de in(0,-9000):
        for dn in(0,9000):   # les tuiles débordent de 9,8 km au sud et à l'est
            c='ABCDEFGH JKLMNPQR STUVWXYZ'.split()[(z-1)%3][int((e+de)//1e5)-1];r='ABCDEFGHJKLMNPQRSTUV'[(int((n+dn)//1e5)+(5 if z%2==0 else 0))%20]
            t=(z,band,c+r)
            if t not in o:o.append(t)
    return z,e,n,o
def scenes(la,lo):
    z,e,n,T=mgrs(la,lo,DZ);o=[]
    def ls(a):
        (z,b,s),y,m=a;x=get(f'{B}?list-type=2&prefix=sentinel-s2-l2a-cogs/{z}/{b}/{s}/{y}/{m}/&delimiter=/').decode();return re.findall(r'<Prefix>(sentinel[^<]*L2A/)',x)
    with cf.ThreadPoolExecutor(12) as ex:
        for r in ex.map(ls,[(t,y,m) for t in T for y in(2023,2024,2025,2026) for m in(7,8)]):o+=r
    def cc(p):
        try:
            q=json.loads(get(B+p+p.split('/')[-2]+'.json'))['properties'];return q['eo:cloud_cover'],p
        except Exception:return 999,p
    with cf.ThreadPoolExecutor(16) as ex:return z,sorted(ex.map(cc,o))
def one(i,la,lo,out):
    z,L=scenes(la,lo);s=(np.arange(1024)+.5)/1024*10000-5000;X,Y=np.meshgrid(s,s);La=la-Y/111320;Lo=lo+X/(111320*math.cos(math.radians(la)))
    for c,p in L[:14]:
        try:
            with rasterio.open('/vsicurl/'+B+p+'TCI.tif') as d:
                e,n=transform('EPSG:4326',d.crs,Lo.ravel(),La.ravel());e=np.array(e);n=np.array(n);co=(e-d.transform.c)/10;ro=(d.transform.f-n)/10
                if co.min()<1 or ro.min()<1 or co.max()>d.width-2 or ro.max()>d.height-2:continue
                c0,r0=int(co.min())-1,int(ro.min())-1;w=rasterio.windows.Window(c0,r0,int(co.max())-c0+3,int(ro.max())-r0+3);a=d.read(window=w).astype(np.float32)
        except Exception as x:print('  ',p[-26:],str(x)[:80]);continue
        if (a.sum(0)==0).mean()>.001 or (a.min(0)>150).mean()>.01:continue
        co-=c0+0.5;ro-=r0+.5;x0=np.floor(co).astype(int).clip(0,a.shape[2]-2);y0=np.floor(ro).astype(int).clip(0,a.shape[1]-2);fx=co-x0;fy=ro-y0
        im=(a[:,y0,x0]*(1-fx)+a[:,y0,x0+1]*fx)*(1-fy)+(a[:,y0+1,x0]*(1-fx)+a[:,y0+1,x0+1]*fx)*fy
        Image.fromarray(im.T.reshape(1024,1024,3).clip(0,255).astype(np.uint8)).save(out,quality=80);print(i,'nuages %.2f'%c,p.split('/')[-2],flush=True);return
    print(i,'rien',len(L),L[:3])
if __name__=='__main__':
    C=dict(rougemont=(45.47509,-73.0724),bellevue=(45.37963,-71.91306),gleason=(45.92661,-71.95037),stjoseph=(48.13434,-66.11601),loupgarou=(45.94371,-74.20978),corbeau=(46.21486,-74.01174),morissette=(46.2235,-76.0962),gregoire=(45.35632,-73.1482))
    with cf.ThreadPoolExecutor(3) as ex:list(ex.map(lambda i:one(i,*C[i],f'/tmp/w/bld/sat-{i}.jpg'),sys.argv[1:] or C))
