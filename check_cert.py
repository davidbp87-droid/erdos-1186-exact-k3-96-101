#!/usr/bin/env python3
"""Exact checker for SDP+triangle lower-bound certificates.

For a colouring x in {+-1}^n, X=xx^T, M = number of monochromatic
3-term APs = (T + <W,X>)/4 where T=#3-APs and W_ij = (#3-APs containing
both i,j)/2 for i!=j, W_ii=0.
Certificate gives rational S=P/Q (claimed PSD), d=d_num/Q, and triangle
rows (ty,a,b,c,y_num/Q), y>=0, where each row is a valid inequality
  ty=0:  X_ab+X_ac+X_bc >= -1
  ty=1: -X_ab-X_ac+X_bc >= -1   (a distinguished)
for X=xx^T.  With E = W/4 - S + Diag(d) - (1/2)A_y, where
(A_y)_ij = 2*sum of signed y over rows containing pair {i,j} (i!=j),
identity:  M = T/4 - sum(d) - 2*sum(y) + <S,X> + sum_r y_r*(ineq_r(X)+1)
              + <E,X>.
Hence M >= T/4 - sum(d) - 2*sum(y) - sum_ij |E_ij|   (exact rationals),
provided S is PSD (checked by exact rational LDL^T) and y>=0.
"""
import json,sys
from fractions import Fraction

def psd_exact(P,n):
    # LDL^T with fractions; require all pivots > 0 (positive definite)
    A=[[Fraction(P[i][j]) for j in range(n)] for i in range(n)]
    for k in range(n):
        piv=A[k][k]
        if piv<=0: return False
        for i in range(k+1,n):
            f=A[i][k]/piv
            if f:
                for j in range(k,n):
                    A[i][j]-=f*A[k][j]
    return True

def check(path):
    cert=json.load(open(path)); n=cert['n']; Q=cert['Q']
    P=[[0]*n for _ in range(n)]; idx=0
    for i in range(n):
        for j in range(i,n):
            P[i][j]=P[j][i]=cert['P_upper'][idx]; idx+=1
    assert idx==len(cert['P_upper'])
    dnum=cert['d_num']; assert len(dnum)==n
    # W numerator: W_ij = w_ij/2, w_ij integer
    w=[[0]*n for _ in range(n)]; T=0
    for dd in range(1,n//2+1):
        for a in range(n-2*dd):
            T+=1
            for i,j in [(a,a+dd),(a,a+2*dd),(a+dd,a+2*dd)]:
                w[i][j]+=1; w[j][i]+=1
    # Ay/2 off-diagonal numerator over Q: sum signed y_num
    Ay=[[0]*n for _ in range(n)]; ysum=0
    for ty,a,b,c,yn in cert['tri_rows']:
        assert yn>=0 and len({a,b,c})==3 and all(0<=v<n for v in (a,b,c))
        ysum+=yn
        pairs=[(a,b,1),(a,c,1),(b,c,1)] if ty==0 else [(a,b,-1),(a,c,-1),(b,c,1)]
        for i,j,sg in pairs:
            Ay[i][j]+=sg*yn; Ay[j][i]+=sg*yn
    # E = W/4 - P/Q + Diag(dnum/Q) - Ay/Q ; common denominator 4Q
    enum_abs=0
    for i in range(n):
        for j in range(n):
            e=Q*w[i][j]//2 if False else None
            # W_ij/4 = w_ij/8 -> over 8Q: Q*w_ij ; -P/Q -> -8P ; diag -> 8*dnum ; -Ay/Q -> -8*Ay
            ev=Q*w[i][j]-8*P[i][j]-8*Ay[i][j]+(8*dnum[i] if i==j else 0)
            enum_abs+=abs(ev)
    # bound = T/4 - sum(dnum)/Q - 2*ysum/Q - enum_abs/(8Q)
    bound=Fraction(T,4)-Fraction(sum(dnum),Q)-Fraction(2*ysum,Q)-Fraction(enum_abs,8*Q)
    ok_psd=psd_exact(P,n)
    print(f"n={n} T={T} rows={len(cert['tri_rows'])} PSD_exact={ok_psd} "
          f"exact_lower_bound={bound} = {float(bound):.6f}")
    return ok_psd,bound

if __name__=='__main__':
    allok=True
    for p in sys.argv[1:]:
        ok,b=check(p); allok=allok and ok
    sys.exit(0 if allok else 1)
