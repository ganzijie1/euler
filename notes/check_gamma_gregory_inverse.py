"""Rational reversion and prime-index checks."""
from flint import fmpq as Q, fmpq_series as S, ctx

def val(n,p):
    count=0
    while n%p==0:
        n//=p
        count+=1
    return count

def test(r,N=200):
    ctx.cap=N+1
    G=1-1/S([Q(1,l+1) for l in range(N+1)])
    f=S([Q(0),r+Q(1,2)]+[-G[n]/n for n in range(2,N+1)])
    b=f.reversion()
    assert all(b[n]>0 for n in range(1,N+1))
    total=0
    blocks=0
    for p in (5,7,11,13,17,19,23,29,31,37,41):
        if not f[1].p%p or not f[1].q%p:
            continue
        for n in range(1,N+1):
            e=val(n,p)
            v=val(int(b[n].p),p)-val(int(b[n].q),p)
            cost=v*(p-1)+2*(n-1)
            assert cost>=0 and (cost==0)==(p**e==n),(p,n,r,v)
            total+=1
        for j in range(p-3):
            x=p*p*b[p+j]+(j+1)*b[j+1]/f[1]
            assert x.q%p and not x.p%p,(r,p,j,x)
            blocks+=1
    return total,blocks

if __name__=="__main__":
    print([sum(col) for col in zip(*(test(r) for r in [Q(1,2),Q(3,5),Q(577,1000)]))],"checks passed")
