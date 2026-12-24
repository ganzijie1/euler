from verify_gamma_cm_gregoryterminal import data
from math import isqrt
from sympy import primerange

def vp(a,q):
    if not a:return 10**6
    k=0
    while a%q==0:
        k+=1
        a//=q
    return k
tests=hits=cases=0
for N in primerange(5,201):
    B=data(N)[2]
    for q in primerange(2,N+1):
        Q=q
        while Q*q<=N:Q*=q
        d=Q-Q//q
        v=[vp(a,q) for a in range(1,N+1)]
        values=[]
        for i in range(N):
            values.append(vp(v[0],q))
            v=[b-a for a,b in zip(v,v[1:])]
        for b,r in enumerate(range(Q-1,N,d)):
            tests+=1
            assert values[r]==b and all(x>b for x in values[r+1:])
            if B[r]%q==0:hits+=1
        if isqrt(N)<q<N:
            h=(N-1)//q
            for r in range(1,N):
                cases+=1
                assert (B[r]%q==0)==(r<=h*q and (r-h)%(q-1)==0),(N,q,r)
print(tests,hits,cases)
