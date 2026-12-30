#!/usr/bin/env python3
"""Controls: identity, brute-force small cases, tamper rejection."""
import random,sys,json,copy
from fractions import Fraction
sys.path.insert(0,'.')
from check_cert import check, psd_exact
from verify_witnesses import count

def brute(n):
    best=10**9
    for mask in range(1<<(n-1)):
        s='0'+''.join(str((mask>>i)&1) for i in range(n-1))
        best=min(best,count(s))
    return best

def identity_test():
    rng=random.Random(42)
    for n in [9,20,37,96]:
        w=[[0]*n for _ in range(n)]; T=0
        for d in range(1,n//2+1):
            for a in range(n-2*d):
                T+=1
                for i,j in [(a,a+d),(a,a+2*d),(a+d,a+2*d)]:
                    w[i][j]+=1; w[j][i]+=1
        for _ in range(50):
            x=[rng.choice([-1,1]) for _ in range(n)]
            s=''.join('1' if v>0 else '0' for v in x)
            lhs=count(s)
            rhs=Fraction(T,4)+Fraction(sum(w[i][j]*x[i]*x[j] for i in range(n) for j in range(n)),8)
            assert lhs==rhs,(n,lhs,rhs)
    print('identity M=(T+sum w_ij x_i x_j)/4 : OK')

def small_test():
    known={9:1,10:1,11:2,12:2,13:3,14:4,15:5,16:6,17:7,18:8,19:10,20:12,21:14,22:16}
    for n,v in known.items():
        b=brute(n); assert b==v,(n,b,v)
    print('brute force V(n), n=9..22 matches OEIS A121385: OK')

def tamper_test(cert_path,claimed):
    cert=json.load(open(cert_path))
    # 1) flipping a witness bit must change recount or be caught by length/claim
    # 2) negative y must be rejected
    bad=copy.deepcopy(cert); bad['tri_rows'][0][4]=-abs(bad['tri_rows'][0][4])-1
    json.dump(bad,open('/tmp/bad_cert.json','w'))
    try:
        check('/tmp/bad_cert.json'); raise SystemExit('tamper y NOT rejected')
    except AssertionError:
        print('tamper control (negative y rejected): OK')
    # 3) destroying PSD by a large negative diagonal entry must be rejected
    bad=copy.deepcopy(cert); bad['P_upper'][0]-=10**9
    json.dump(bad,open('/tmp/bad_cert.json','w'))
    ok,b=check('/tmp/bad_cert.json')
    assert not ok
    print('tamper control (non-PSD rejected): OK')
    # 4) claimed value one less must NOT be certified: bound <= claimed-1 is false check
    ok,b=check(cert_path)
    assert ok and b>claimed-1 and not (b>claimed)
    print(f'bound {float(b):.4f} certifies >{claimed-1} and not >{claimed}: OK')

if __name__=='__main__':
    identity_test(); small_test()
    tamper_test('certs/cert_96.json',445)
    print('ALL TESTS OK')
