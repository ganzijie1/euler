from flint import acb_mat, acb_poly, arb, ctx
from math import comb, factorial
from sympy import primerange, nextprime

def verify(a,m):
    ctx.prec=50*m+256
    rising=[factorial(a+k-1)//factorial(a-1) for k in range(m+1)]
    roots=acb_poly([comb(m,k)*rising[k] for k in range(m,-1,-1)]).roots(tol=arb(2)**(-ctx.prec+80))
    V=acb_mat([[(-r)**j for r in roots] for j in range(m)])
    moment=acb_mat([[factorial(a)//factorial(a-j)] for j in range(m)])
    weights=V.solve(moment)
    h=sum(arb(1)/k for k in range(1,a+1))
    y=[weights[i,0]*(-r).log() for i,r in enumerate(roots)]
    for j in range(m):
        if j:
            h+=arb(1)/(a+j)
            y=[-t*(a+j)/r for t,r in zip(y,roots)]
        diff=(h-sum(y)-arb.const_euler())*(-1)**j
        bound=arb(factorial(a-1)*factorial(m-1))/(factorial(a+m-1)*comb(m,j+1))
        assert diff.imag.contains(0) and diff.real>0 and diff.real<bound,(a,m,j,diff)
        if not j:
            first=diff.real
    return first

if __name__=="__main__":
    for n in [2,4,8,16,32]:
        e=verify(n,n)
        print(n,(e*(arb(27)/2)**n/(arb.pi()*(arb(5)/3).sqrt())).str(10))
    count=0
    for q in primerange(5,80):
        a=int(nextprime(q//2))
        m=q-a+1
        verify(a,m)
        count+=m
    print(count)
