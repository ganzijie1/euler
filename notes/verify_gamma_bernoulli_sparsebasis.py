from fractions import Fraction as F
from math import prod
from pathlib import Path
import json


def check(w,s,a):
    assert prod(F(n)**v for n,v in w.items())==1
    S=peak=0
    H=R=bound=F(0)
    for n in range(1,max(w)+1):
        H+=F(1,n)
        c=w.get(n,0)
        S+=c
        assert S>=0
        peak=max(peak,S)
        R+=c*(H-F(1,2*n))
        bound+=F(c,12*n*n)
    assert S==s and R==a and bound>0
    return peak,float(bound)

if __name__=='__main__':
    pairs=[(33,19),(59,34)]
    data=json.loads(Path(__file__).with_name('gamma_bernoulli_sparsebasis.json').read_text())
    assert len(data)==2
    (s,a),(t,b)=pairs
    assert s*b-t*a==1
    for weights,(s,a) in zip(data,pairs):
        w={int(n):v for n,v in weights.items()}
        assert all(14<=n<=100 and type(v)==int for n,v in w.items())
        peak,bound=check(w,s,a)
        assert peak<=300
        print(s,a,len(w),peak,bound)
