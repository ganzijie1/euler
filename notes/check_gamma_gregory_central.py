from flint import fmpq as Q, fmpz_mat as Z, fmpq_mat as R, arb, ctx
from sympy import factorint, primerange
from math import comb, log, lcm


def matrix(n,lo,hi):
    h=[Q(1)]
    for j in range(1,n+1):
        h.append(-sum(h[j-i]/(i+1) for i in range(1,j+1)))
    vals=[]
    for m in range(1,hi+1):
        if m>=lo:
            vals.append(-sum(h[k]/k for k in range(1,n+1)))
        h=[h[0]]+[h[k]-h[k-1] for k in range(1,n+1)]
    primes=list(primerange(2,hi+1))
    a=Z([[factorint(m).get(p,0) for p in primes] for m in range(lo,hi+1)])
    t,b=a.hnf(transform=True)
    ker=Z(b.tolist()[t.rank():])
    assert not any((ker*a).entries())
    y=R([[v] for v in vals])
    g,den=(ker*y).transpose().numer_denom()
    d=ker.nrows()
    z=Z(g.tolist()+[[int(i==j)*den for j in range(d)] for i in range(d)]).hnf()
    basis=Z(z.tolist()[:d]).inv().transpose()*den
    basis,scale=basis.numer_denom()
    assert scale==1
    w=(basis*ker).lll()
    rational=w*y
    assert rational.numer_denom()[1]==1
    return w,rational


def check(n):
    lo=n//4
    hi=n+1-lo
    w,r=matrix(n,lo,hi)
    ctx.prec=4*n+100
    results=[]
    for i,row in enumerate(w.tolist()):
        mass=sum(row)
        if mass:
            a=sum(abs(c) for c in row)
            b=sum(Q(abs(c),comb(n-1,j+lo-1)) for j,c in enumerate(row))
            error=mass*arb.const_euler()-int(r[i,0])
            results.append((log(int(a)),int(mass),int(r[i,0]),float(b),error.str(6)))
    print(n,w.nrows(),len(results),min(results) if results else None,flush=True)


if __name__=='__main__':
    for n in [32,48,64,80,96,112,128]:
        check(n)
