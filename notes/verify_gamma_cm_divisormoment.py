"""Exact polynomial coefficients, Arb evaluation at (2 pi)^-4."""
from math import comb,lcm
from flint import fmpq as Q, arb,ctx
from functools import lru_cache

def harm(n):
    return sum(Q(1,k) for k in range(1,n+1))

@lru_cache(None)
def poly(B,m):
    L=4*m
    norm=Q((2*L+1)*comb(2*L,L),B)
    d=[0]*B
    for r in range(1,B):
        for i in range(r,B,r):d[i]+=1
    M=[sum(d[1:])]
    zz=d.copy()
    for j in range(2*L):
        for i in range(1,B):zz[i]*=i
        M.append(sum(zz))
    F=[Q(0)]*L+[(-1)**j*comb(L,j)*norm/B**(L+j) for j in range(L+1)]
    E=[Q(1)]
    for j in range(1,m+1):
        E=[a-b/(j*j) for a,b in zip(E+[Q(0)],[Q(0)]+E)]
    out=[]
    for e in E:
        out.append(e*sum(a*b for a,b in zip(F,M)))
        F=[j*j*(j-1)**2*x for j,x in enumerate(F) if j>=2]
    out[0]+=harm(2*L+1)-harm(L)
    return out

def test(k,m):
    B=2**k
    a=poly(B,m)
    b=poly(2*B,2*m)
    T=[((k+1)*(a[i] if i<=m else 0)-k*y)/2 for i,y in enumerate(b)]
    DD=lcm(*(int(x.q) for x in T))
    ctx.prec=10*B+512
    z=(2*arb.pi())**(-4)
    val=arb(0)
    for x in reversed(T):
        val=z*val+arb(x)
    err=val-arb.const_euler()
    assert not err.contains(0)
    def logabs(y):
        return round(float(abs(y).log()/arb(10).log()),3)
    print(B,m,'constant',logabs(arb(T[0])-arb.const_euler()),'full',logabs(err),'bits',DD.bit_length(),flush=True)
if __name__=='__main__':
    for k in [5,6,7,8]:
        for m in [2**(k-5),2**(k-4),2**(k-3)]:
            test(k,m)
