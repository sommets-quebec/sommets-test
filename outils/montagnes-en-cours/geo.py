import numpy as np,math,io,os,json,base64,urllib.request,concurrent.futures as cf
from PIL import Image
CA=os.path.expanduser('~/.ccr/ca-bundle.crt');import ssl;CTX=ssl.create_default_context(cafile=CA)
def get(u):
    for i in range(3):
        try:return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'terrain-builder/1.0'}),timeout=30,context=CTX).read()
        except Exception as e:err=e
    raise err
_T={}
def tile(z,x,y):
    if (z,x,y) not in _T:
        a=np.asarray(Image.open(io.BytesIO(get(f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png'))).convert('RGB')).astype(np.float64)
        _T[z,x,y]=a[...,0]*256+a[...,1]+a[...,2]/256-32768
    return _T[z,x,y]
def sample(la,lo,z):
    la=np.asarray(la,float);lo=np.asarray(lo,float);n=2**z*256
    X=(lo+180)/360*n-.5;r=np.radians(la);Y=(1-np.log(np.tan(r)+1/np.cos(r))/math.pi)/2*n-.5
    x0=np.floor(X).astype(int);y0=np.floor(Y).astype(int);fx=X-x0;fy=Y-y0
    need={(z,int(a)//256,int(b)//256) for dx in(0,1) for dy in(0,1) for a,b in zip((x0+dx).ravel(),(y0+dy).ravel())}
    with cf.ThreadPoolExecutor(12) as e:list(e.map(lambda t:tile(*t),need))
    def at(a,b):
        o=np.empty(a.shape)
        for t in {(int(u),int(v)) for u,v in zip((a//256).ravel(),(b//256).ravel())}:
            m=(a//256==t[0])&(b//256==t[1]);o[m]=_T[z,t[0],t[1]][b[m]%256,a[m]%256]
        return o
    return (at(x0,y0)*(1-fx)+at(x0+1,y0)*fx)*(1-fy)+(at(x0,y0+1)*(1-fx)+at(x0+1,y0+1)*fx)*fy
def grid(la,lo,half,n,z,cell=False):
    s=np.linspace(-half,half,n)*1000 if not cell else (np.arange(n)+.5)/n*2000*half-1000*half
    x,y=np.meshgrid(s,s);return sample(la-y/111320,lo+x/(111320*math.cos(math.radians(la))),z)
D='/home/user/sommets-test/data/'
def dec(i):
    d=json.load(open(f'{D}m/{i}.json'));return d,np.frombuffer(base64.b64decode(d['h']),dtype='<i2').reshape(d['n'],d['n']).astype(float)
