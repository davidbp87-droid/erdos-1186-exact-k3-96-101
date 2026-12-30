import sys,time,itertools,pickle,os
import numpy as np, cvxpy as cp
from scipy.sparse import lil_matrix
WIT={96:445,97:455,98:464,99:475,100:485,101:495,102:505,103:515,104:526,105:536,106:548,107:558,108:569,109:580,110:592}
def solve(n):
    target=WIT[n]
    W=np.zeros((n,n)); T=0; aps=[]
    for d in range(1,n//2+1):
        for a in range(n-2*d):
            T+=1; aps.append((a,a+d,a+2*d))
            for i,j in [(a,a+d),(a,a+2*d),(a+d,a+2*d)]:
                W[i,j]+=0.5; W[j,i]+=0.5
    specs=[(0,a,b,c) for a,b,c in aps]
    for rd in range(6):
        A=lil_matrix((len(specs),n*n))
        for r,(ty,a,b,c) in enumerate(specs):
            pairs=[(a,b,1),(a,c,1),(b,c,1)] if ty==0 else [(a,b,-1),(a,c,-1),(b,c,1)]
            for i,j,sg in pairs:
                A[r,i*n+j]+=sg; A[r,j*n+i]+=sg
        X=cp.Variable((n,n),symmetric=True)
        cons=[X>>0,cp.diag(X)==1,A.tocsr()@cp.vec(X,order='C')>=-2*np.ones(len(specs))]
        prob=cp.Problem(cp.Minimize((T+cp.sum(cp.multiply(W,X)))/4),cons)
        t0=time.time(); prob.solve(solver=cp.CLARABEL)
        print(n,'round',rd,'rows',len(specs),'bound',prob.value,'target',target,'time',round(time.time()-t0,1),prob.status,flush=True)
        with open(os.path.expanduser(f'~/workspace/erdos-research/bj4-work/cert_raw_{n}.pkl'),'wb') as f:
            pickle.dump({'n':n,'bound':prob.value,'specs':specs,'X':X.value,'dual_tri':cons[2].dual_value,'dual_diag':cons[1].dual_value,'dual_psd':cons[0].dual_value},f)
        if prob.value>target-1+0.12: break
        Xv=X.value; viol=[]; existing=set(specs)
        for a,b,c in itertools.combinations(range(n),3):
            s=Xv[a,b]+Xv[a,c]+Xv[b,c]
            if s<-1-1e-5 and (0,a,b,c) not in existing: viol.append((s,(0,a,b,c)))
            for (i,j,k) in [(a,b,c),(b,a,c),(c,a,b)]:
                s=-Xv[i,j]-Xv[i,k]+Xv[j,k]
                if s<-1-1e-5 and (1,i,j,k) not in existing: viol.append((s,(1,i,j,k)))
        viol.sort(key=lambda z:z[0])
        print(n,'violated',len(viol),flush=True)
        if not viol: break
        specs += [s for _,s in viol[:4000]]
for n in [int(a) for a in sys.argv[1].split(',')]: solve(n)
