from math import comb, lcm, gcd
from sympy import primerange

def check(p,h):
    q=p**h
    P=q//p
    mod=p*q
    T=lcm(*range(1,q+1))//q
    def logunit(n):
        return ((pow(n,(p-1)*mod,mod**2)-1)//mod*pow(p-1,-1,mod))%mod
    def scaled(j):
        if j%q==0:
            return 0
        x=j
        while x%p==0:
            x//=p
        return j*(logunit(x)-logunit(T)-1)%mod
    seq=[scaled(j) for j in range(3*q)]
    for _ in range(q):
        seq=[(b-a)%mod for a,b in zip(seq,seq[1:])]
    assert all(b==(q if i%P==0 else 0) for i,b in enumerate(seq))
    for _ in range(P-1):
        seq=[(b-a)%mod for a,b in zip(seq,seq[1:])]
    assert all(b==q for b in seq)
    return 2*q

samples=0
for p in primerange(5,60):
    q=p
    h=1
    while q<=1400:
        samples+=check(p,h)
        q*=p
        h+=1
print(samples,'differences')
cases=0
for d in range(5,121):
    D=lcm(*range(1,d+1))
    for p in primerange(5,d+1):
        for multiplier in (1,p):
            Q=D*multiplier
            residue=sum((-1)**(j-1)*comb(d,j) for j in range(1,d+1) if Q//gcd(Q,j)%p==0)
            assert residue%p==int(multiplier>1)
            cases+=1
print(cases,'forward grid checks')
