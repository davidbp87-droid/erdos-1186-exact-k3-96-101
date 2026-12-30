import pickle,json,sys,os
import numpy as np
from fractions import Fraction
Q=10_000_000; TAU=3000  # tau=TAU/Q=3e-4 diagonal shift
def convert(n):
    d=pickle.load(open(os.path.expanduser(f'~/workspace/erdos-research/bj4-work/cert_raw_{n}.pkl'),'rb'))
    S=(d['dual_psd']+d['dual_psd'].T)/2; diag=d['dual_diag']; y=d['dual_tri']; specs=d['specs']
    P=np.rint(S*Q).astype(object)
    for i in range(n): P[i,i]+=TAU
    dnum=[int(round(float(diag[i])*Q))+TAU for i in range(n)]
    rows=[]
    for (ty,a,b,c),yy in zip(specs,y):
        yn=int(np.floor(float(yy)*Q))
        if yn>0: rows.append([ty,a,b,c,yn])
    cert={'n':n,'Q':Q,'bound_float':float(d['bound']),'d_num':dnum,
          'P_upper':[int(P[i,j]) for i in range(n) for j in range(i,n)],
          'tri_rows':rows}
    out=os.path.expanduser(f'~/workspace/erdos-research/bj4-work/pkg/certs/cert_{n}.json')
    json.dump(cert,open(out,'w'))
    print(n,'rows kept',len(rows),'of',len(specs),'bound_float',d['bound'],'size',os.path.getsize(out))
for n in [int(a) for a in sys.argv[1].split(',')]: convert(n)
