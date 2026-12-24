"""Check the Cauchy identity and prime-power Gregory determinant valuations."""
from flint import ctx, fmpq as Q, fmpq_mat, fmpq_series
from math import factorial,prod

def vp(n,p):
    assert n
    e=0
    while n%p==0:
        n//=p
        e+=1
    return e

def test():
    ctx.cap=170
    G=1-1/fmpq_series([Q(1,k+1) for k in range(ctx.cap)])
    for n in range(1,31):
        c=fmpq_mat(n,n,[G[i+j+1] for i in range(n) for j in range(n)]).det()
        assert c==prod(Q(factorial(i)**2*factorial(i+1),factorial(i+n+1)) for i in range(n))
    cases=0
    for p in [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47]:
        n=p
        a=1
        while n<=81:
            d=fmpq_mat(n,n,[G[i+j+1]/(i+j+1) for i in range(n) for j in range(n)]).det()
            assert vp(d.q,p)-vp(d.p,p)==n*(n//(p-1)+a),(n,p)
            n*=p
            a+=1
            cases+=1
    ds=[Q(1)]
    pairs=0
    for n in range(1,61):
        ds.append(fmpq_mat(n,n,[G[i+j+1]/(i+j+1) for i in range(n) for j in range(n)]).det())
        for p in range(max(n+1,5),2*n):
            if any(p%k==0 for k in range(2,p) if k*k<=p):
                continue
            u,h=p-n,2*n-p
            rem=p**(2*h)*ds[n]-(-1)**(h*(h+1)//2)*(ds[u]+(ds[u-1] if h==1 else 0))
            assert rem.q%p and rem.p%p==0,(p,n)
            pairs+=1
    multiples=0
    for n in range(1,len(ds)):
        for k in range(1,n+1):
            p=n//k
            if n%k or p<=2*k+1 or any(p%a==0 for a in range(2,p)):
                continue
            small=fmpq_mat(k,k,[Q(-1,(i+j+1)*factorial(i+j+1)) for i in range(k) for j in range(k)]).det()
            val=ds[n]*p**(n+n*k)-(-1)**(k*p*(p-1)//2)*small**p
            assert val.q%p and val.p%p==0,(n,p)
            multiples+=1
    print(30,cases,pairs,multiples,"passed")

if __name__=="__main__":
    test()
