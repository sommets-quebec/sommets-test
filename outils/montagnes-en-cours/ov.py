import pyarrow.fs as fs, pyarrow.parquet as pq, pyarrow as pa, pyarrow.compute as pc, os,sys,json,concurrent.futures as cf
from urllib.parse import urlparse
pr=urlparse(os.environ.get('HTTPS_PROXY') or os.environ['https_proxy'])
S=fs.S3FileSystem(anonymous=True,region='us-west-2',proxy_options={'scheme':'http','host':pr.hostname,'port':pr.port,**({'username':pr.username,'password':pr.password} if pr.username else {})},tls_ca_file_path=os.path.expanduser('~/.ccr/ca-bundle.crt')) if 'tls_ca_file_path' in fs.S3FileSystem.__init__.__doc__+str(fs.S3FileSystem.__doc__) else None
if S is None:
    fs.initialize_s3 if 0 else None
    S=fs.S3FileSystem(anonymous=True,region='us-west-2',proxy_options=os.environ.get('HTTPS_PROXY'))
REL='overturemaps-us-west-2/release/2026-12-16.0/'
def groups(theme,typ,box):
    d=f'{REL}theme={theme}/type={typ}/';F=[f.path for f in S.get_file_info(fs.FileSelector(d)) if f.path.endswith('.parquet')]
    def one(p):
        m=pq.ParquetFile(S.open_input_file(p)).metadata;o=[]
        ix={m.schema.column(i).path:i for i in range(m.num_columns)}
        for g in range(m.num_row_groups):
            r=m.row_group(g);s=lambda c:r.column(ix[c]).statistics
            if s('bbox.xmin').min<=box[2] and s('bbox.xmax').max>=box[0] and s('bbox.ymin').min<=box[3] and s('bbox.ymax').max>=box[1]:o.append(g)
        return p,o
    with cf.ThreadPoolExecutor(24) as e:return [x for x in e.map(one,F) if x[1]]
def read(theme,typ,box,cols,flt=None):
    def one(a):
        p,g=a;t=pq.ParquetFile(S.open_input_file(p)).read_row_groups([g],columns=cols)
        b=t['bbox'].combine_chunks();f=lambda n:pc.struct_field(b,n)
        m=pc.and_(pc.and_(pc.less_equal(f('xmin'),box[2]),pc.greater_equal(f('xmax'),box[0])),pc.and_(pc.less_equal(f('ymin'),box[3]),pc.greater_equal(f('ymax'),box[1])))
        t=t.filter(m)
        return flt(t) if flt else t
    G=[(p,g) for p,gs in groups(theme,typ,box) for g in gs];print('groupes',len(G),file=sys.stderr)
    with cf.ThreadPoolExecutor(3) as e:L=list(e.map(one,G))
    return pa.concat_tables(L) if L else None
