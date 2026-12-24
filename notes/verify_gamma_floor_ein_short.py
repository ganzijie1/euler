"""Check underdetermined Hermite-Padé systems in the divided-power basis."""
from flint import fmpz_mat
from math import comb, factorial, lcm, gcd
from sympy import primerange


def short_rows(d,k,order):
    scale=lcm(*range(1,order))
    g=[0]+[(-1)**(i-1)*(k+1-k*2**i)*(scale//i) for i in range(1,order)]
    def entry(n,j):
        return comb(n,j)*g[n-j] if j<=n else 0
    penalty=1<<(50*d)
    rows=[[int(j==i) for j in range(d+1)]+[penalty*entry(n,i) for n in range(d+1,order)]
          for i in range(d+1)]
    reduced=fmpz_mat(rows).lll()
    result=[]
    for row in reduced.tolist():
        if any(row[d+1:]):
            continue
        v=list(map(int,row[:d+1]))
        product=[sum(entry(n,j)*v[j] for j in range(d+1)) for n in range(order)]
        assert not any(product[d+1:])
        a=[-x for x in product[:d+1]]
        b=[scale*x for x in v]
        common=gcd(*a,*b)
        a,b=([x//common for x in w] for w in (a,b))
        assert all(scale*(a[n] if n<=d else 0)+sum(entry(n,j)*b[j] for j in range(d+1))==0
                   for n in range(order))
        for p in primerange(k+1,order):
            if p*p>order:
                assert all(t%p==0 for t in b[:order-p])
        z=2**k
        values=[sum(x*(factorial(d)//factorial(j))*z**j for j,x in enumerate(w)) for w in (a,b)]
        result.append((max(abs(x).bit_length() for x in a+b),*values))
    result.sort()
    first=next(w for w in result if w[1:]!=(0,0))
    second=next(w for w in result if w[1]*first[2]!=w[2]*first[1])
    return len(result),first[0],second[0]


if __name__=='__main__':
    for d in (17,29,41,53,67,83,97,127):
        for k in (2,4,6):
            print(d,k,short_rows(d,k,2*d-d//4),flush=True)
