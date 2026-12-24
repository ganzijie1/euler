"""Standard-library verification of all arithmetic and the beta bound."""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import json

w = json.loads(Path(__file__).with_name("gamma_four_37.json").read_text())
p,h,L,N = 37,36,38,186
assert len(w)==N-h-L+1 and all(type(x)==int for x in w)
b = [sum(v*comb(N-h-s,r) for s,v in enumerate(w,L)) for r in range(len(w))]
coeff = [0]*(N+1)
for r,v in enumerate(b):
    for j in range(h+r+1):
        t = N-h-r+j
        coeff[t] += (-1)**j*comb(h+r,j)*comb(t+h-1,h)*v
target = [0]*(N+1)
for t,a in [(p+1,3),(2*p+1,-5),((3*p+1)//2,-4),((5*p+1)//2,6)]:
    target[t] -= a
    target[2*t] += a
logs = [0]*(N+1)
H = [F(0)]
for t in range(1,N+1):
    assert (coeff[t]-p*target[t])%(p*p) == 0
    H.append(H[-1]+F(1,t))
    n = t
    for d in range(2,t+1):
        while n%d==0:
            logs[d] += coeff[t]
            n //= d
assert not any(logs)
x = sum(coeff)
a = sum(c*H[t-1] for t,c in enumerate(coeff) if t)
assert x==b[0] and x%(p*p)==0 and x!=0
assert a.denominator==1 and (20*a+1)%p==0
assert a==x*(H[N-1]+H[h])-sum(F(v,r*comb(N-1,r)) for r,v in enumerate(b) if r)
bound = sum(F(abs(v),9*h*N*comb(N-1,h+r)) for r,v in enumerate(b))
assert bound*2**56 < 1
print(x,a,float(bound))

# Euler--Maclaurin at 64, with the first omitted term bounding the error.
B = [F(1)]
for j in range(1,33):
    B.append(-sum(comb(j+1,i)*B[i] for i in range(j))/F(j+1))
log2lo = sum(F(2,(2*i+1)*3**(2*i+1)) for i in range(65))
log2tail = F(9,4*131*3**131)
base = H[64]-6*log2lo-F(1,128)+sum(B[j]/(j*64**j) for j in range(2,32,2))
err = 6*log2tail+abs(B[32]/(32*64**32))
low = x*base-a-abs(x)*err
high = x*base-a+abs(x)*err
assert low*high>0 and max(abs(low),abs(high)) < bound
assert F(159045769,10**26)<low<high<F(159045770,10**26)
print(float(low),float(high),float(high-low))
