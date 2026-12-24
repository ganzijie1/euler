from fractions import Fraction as Q
from math import prod
from pathlib import Path
import json


data=json.loads(Path(__file__).with_name('gamma_bernoulli_pos100.json').read_text())
w={int(n):v for n,v in data.items()}
assert len(w)==69 and all(14<=i<=100 and type(c)==int for i,c in w.items())
mass=0
a=b=f=Q(0)
for n in range(1,101):
    f+=Q(1,n)
    mass+=w.get(n,0)
    assert mass>=0
    a+=w.get(n,0)*(f-Q(1,2*n))
    b+=Q(w.get(n,0),n*n)
assert prod(Q(n)**v for n,v in w.items())==1
assert a==15 and mass==26 and 0<b<Q(1,10)
assert b/12<Q(761044,10**8)
print(mass,a,b,float(b/12))
