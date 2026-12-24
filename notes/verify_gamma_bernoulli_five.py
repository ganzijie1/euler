from fractions import Fraction
from flint import arb, ctx


def five(N, lam=Fraction(1,2)):
    pairs = [(27,25),(125,81)]
    assert all(lam*u<v<u for u,v in pairs)
    for b in range(N.bit_length()):
        n,a=5**b,0
        if n>N:
            raise ValueError("no smooth node")
        while n<=lam*N:
            n*=3
            a+=1
        if n<=N:
            break
    w = {n:1}
    for (u,v), k in zip(pairs,(3*a+4*b,2*a+3*b)):
        m = N//u
        m -= 1-m%2
        assert lam*N < v*m < u*m <= N
        w[v*m]=w.get(v*m,0)+k
        w[u*m]=w.get(u*m,0)-k
    pos=neg=1
    s=0
    for j in sorted(w):
        assert j%2 and lam*N<j<=N
        s+=w[j]
        assert s>=0
        pos*=j**max(w[j],0)
        neg*=j**max(-w[j],0)
    assert pos==neg and s==1
    return w


if __name__=='__main__':
    ctx.prec=384
    for n in (1000,5000,10000,100000,10**9,10**20):
        w=five(n)
        # Use the digamma evaluation only for the numerical check.
        gap=sum(c*(arb(j+1).digamma()-arb(1)/(2*j)) for j,c in w.items())
        bound=sum(Fraction(c,12*j*j) for j,c in w.items())
        assert -arb(bound.numerator)/bound.denominator < gap < 0
        print(n,sorted(w.items()),float(-gap),flush=True)
