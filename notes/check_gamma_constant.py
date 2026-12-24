"""Independent exact rational verification of the polynomial criterion."""
from math import comb
from fractions import Fraction as F
from pathlib import Path
import json


def verify(h,L,z):
    assert all(type(v)==int for v in z)
    N=L+len(z)-1
    for j in range(h):
        assert sum(v*comb(n-1,j) for n,v in enumerate(z,L))==0
    H=[F(0)]
    for i in range(1,N):
        H.append(H[-1]+F(1,i))
    vals=[0]*(N+1)
    A=F(0)
    for t,v in enumerate(z,L):
        c=v*comb(t+h-1,h)
        A+=c*H[t-1]
        m=t
        for d in range(2,t+1):
            while m%d==0:
                m//=d
                vals[d]+=c
    assert not any(vals) and A.denominator==1
    y=[-1]+[0]*(L-2)+z
    norm=sum(F(u*v,1+i+j) for i,u in enumerate(y) if u
             for j,v in enumerate(y) if v)
    print(h,L,N,float(norm))
    return norm


if __name__=='__main__':
    poly=json.loads(Path(__file__).with_name("gamma_constant_17.json").read_text())
    assert verify(16,18,poly)<F(1,2)
