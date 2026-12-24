from flint import arb,arb_mat,ctx
from math import comb
from sympy import primerange


def recover(N):
    primes=list(primerange(2,2*N+2))
    def val(n,p):
        t=0
        while n%p==0:
            n//=p
            t+=1
        return t
    vals=[[val(j,p) for p in primes] for j in range(1,2*N+2)]
    rows=[]
    c=[]
    for m in range(1,N+1):
        n=m+1
        v=list(map(arb,vals[n-1]))
        f=sum(arb(1)/i for i in range(1,n+1))-arb(1)/(2*n)
        for k in range(1,m+1):
            w=[sum((-1)**abs(j)*comb(2*k,k+j)*vals[n-1+j][i]
                 for j in range(-k,k+1)) for i in range(len(primes))]
            if k==m:
                logs=[arb(p).log() for p in primes]
                t=(arb.const_euler()-f+sum(x*z for x,z in zip(v,logs)))/sum(x*z for x,z in zip(w,logs))
                c.append(t)
            v=[x-c[k-1]*y for x,y in zip(v,w)]
        rows.append([arb(1)]+v)
    det=arb_mat(rows).det()
    assert not det.contains(0)
    print(N,len(primes),float(det))
    if N==7:
        for i in range(N):
            minor=arb_mat([r[1:] for j,r in enumerate(rows) if j!=i]).det()
            print(i+1,float(minor))
        jac=arb_mat([[sum((-1)**abs(j)*comb(2*k,k+j)*arb(m+1+j).log()
                          for j in range(-k,k+1)) if k<=m else arb(0)
                      for k in range(1,N+1)] for m in range(1,N+1)])
        v=jac.solve(arb_mat([r[1:] for r in rows]))
        for i in range(N):
            d=arb_mat([[v[j,k] for k in range(6)] for j in range(7) if j!=i]).det()
            assert not d.contains(0)
            print(i+1,float(d))


if __name__=='__main__':
    ctx.prec=512
    recover(7)
    recover(8)
