#!/usr/bin/env python3
"""Literal recount of witnesses (independent of certificate checker)."""
import sys
def count(s):
    x=[int(ch) for ch in s]; n=len(x); c=0
    for d in range(1,n//2+1):
        for a in range(n-2*d):
            if x[a]==x[a+d]==x[a+2*d]: c+=1
    return c
def main(path='witnesses.txt',only=None):
    ok=True
    for line in open(path):
        n,claimed,s=line.split(); n=int(n); claimed=int(claimed)
        if only and n not in only: continue
        c=count(s); good=(len(s)==n and c==claimed)
        print(n,'claimed',claimed,'recount',c,'OK' if good else 'FAIL')
        ok=ok and good
    return ok
if __name__=='__main__':
    only={int(a) for a in sys.argv[2].split(',')} if len(sys.argv)>2 else None
    sys.exit(0 if main(sys.argv[1] if len(sys.argv)>1 else 'witnesses.txt',only) else 1)
