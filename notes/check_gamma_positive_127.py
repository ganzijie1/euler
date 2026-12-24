"""Check a positive Jacobi form using only integer arithmetic and fractions."""
from math import comb
from pathlib import Path
from fractions import Fraction as Q
import json


def check_sign(c,depth=0):
    if min(c)>=0:
        assert max(c)>0
        return 1
    assert depth<24 and c[0]>=0 and c[-1]>=0
    d=len(c)-1
    # Substitute (X,Y)=(2U+V,V) or (U,U+2V).
    first=[2**i*sum(comb(k,i)*c[k] for k in range(i,d+1)) for i in range(d+1)]
    second=[2**(d-i)*sum(comb(d-k,d-i)*c[k] for k in range(i+1)) for i in range(d+1)]
    return check_sign(first,depth+1)+check_sign(second,depth+1)


data=json.loads(Path(__file__).with_name('gamma_positive_127.json').read_text())
p=data['p']
h=(p-3)//8
c=data['c']
assert p==127 and len(c)==p-2*h+1 and all(type(x)==int for x in c)
leaves=check_sign(c)
w=[0]*h+[(-1)**(i+h)*x for i,x in enumerate(c)]+[0]*h
coef=[sum((-1)**j*comb(m,j)*comb(p+m-j,m)*w[m] for m in range(j,p+1))
      for j in range(p+1)][::-1]
assert sum(w)==sum(coef)==data['S']
H=Q(0)
A=Q(0)
exponents={}
for n,v in enumerate(coef):
    if n:
        H+=Q(1,n)
    A+=v*H
    t=n+1
    for q in range(2,t+1):
        while t%q==0:
            exponents[q]=exponents.get(q,0)+v
            t//=q
assert not any(exponents.values()) and A==data['A'] and A.denominator==1
fourier=[0]*(2*p+1)
for m,v in enumerate(w):
    if v:
        for i in range(2*m+1):
            x=v*comb(2*m,i)
            for j in range(2*(p-m)+1):
                fourier[i+j]+=x*(-1)**j*comb(2*(p-m),j)
bound=Q(sum(map(abs,fourier)),(p+1)*4**p)
assert 0<bound<Q(71,10**17)
print('S',sum(w),'A',A,'leaves',leaves,'upper',float(bound),'inverse floor',int(1/bound))
