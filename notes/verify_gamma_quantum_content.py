from verify_gamma_quantum_path import generate,fmpq
from math import gcd
from collections import deque
data=deque(maxlen=6)
for j,h,H,M,C,T,P,d in generate(385):
    data.append((H,M,C))
    if j<35:continue
    for c in (fmpq(0),fmpq(2,3),fmpq(11,19)):
        raw=[]
        base=[]
        for G,m,w in data:
            a,b,r=G[0,2],G[1,2],G[2,2]
            v=(a+T*b+c*r)*b
            assert v.q==1 and m%(w-c).q==0
            raw.append(int(v.p))
            base.append(int(m//(w-c).q))
        g=gcd(*raw)
        f=gcd(*base)
        assert g and g%f==0
        if j-5 in (30,31,40,80,130,230,380):print(j-5,c,f.bit_length(),g//f)
print('passed',3*(385-34))
