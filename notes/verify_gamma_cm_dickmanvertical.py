from collections import defaultdict
from math import factorial

def step(P,p,j):
    out=defaultdict(int)
    for (n,k),v in P.items():
        out[n+1,k]-=v*n
        out[n,k]-=k*v
        out[n+1,k+j]+=v
    return {t:c%p for t,c in out.items() if c%p}

count=0
for p in [3,5,7,11,13,17,19,23]:
    for j in range(1,p-1):
        A={(0,0):1}
        for n in range(p):
            A=step(A,p,j)
        C=A
        for n in range(p,p*p):
            C=step(C,p,j)
        expected={(p*p,j*p*p):1}
        for k in range(1,p):
            expected[(p*(k+1),j*p)]=(-1)**k*factorial(k)*pow(j,-k,p)%p
        assert all((C.get(t,0)-A.get(t,0)-expected.get(t,0))%p==0
            for t in C.keys()|A.keys()|expected.keys())
        count+=1
print(count)
