from math import isqrt
from flint import fmpq, ctx, arb


def check(n):
    k = isqrt(64*n-1)+1
    ctx.prec = 30*n+700
    p,q,a = [fmpq(0),fmpq(1)],[1,2],[0,1]
    for j in range(1,2*n+2*k):
        p.append(2*(j+1)*p[-1]-j*j*p[-2]-1+fmpq(2,j+1))
        for v in (q,a):
            v.append(2*(j+1)*v[-1]-j*j*v[-2])
    h = [fmpq(0)]
    for j in range(1,len(p)):
        h.append(h[-1]+fmpq(1,j))
    for j in (2*k,2*k+1,len(p)-1):
        w = 1
        total = fmpq(0)
        for l in range(j+1):
            total += (2*h[j-l]-h[l])*w
            w = w*(j-l)**2//(l+1)
        assert total==p[j]
    def det(v):
        old = [arb(1)]*(len(v)+2)
        row = list(map(arb,v[2*k:]))
        for j in range(2,n+1):
            old,row = row,[(row[i]*row[i+2]-row[i+1]**2)/old[i+2] for i in range(len(row)-2)]
            assert row[0]>0
        return row[0]
    gamma = arb.const_euler()
    inv_e = arb(-1).exp()
    eint = -arb(-1).ei()
    u = det([x-gamma*y for x,y in zip(p,q)])
    r = det([y*eint-x*inv_e for x,y in zip(a,q)])
    b = det(q)
    assert 0<u and u<r
    print(n,k,((b/u).log()/(n*arb(n).sqrt())).str(8),(1-u/r).str(5),flush=True)


if __name__=="__main__":
    for n in (8,16,32,64,128,256):
        check(n)
