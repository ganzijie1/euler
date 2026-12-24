"""Exact rank-one linear determinant and residue checks."""
from flint import fmpq as Q, fmpq_series, fmpq_mat, ctx
from math import log

def test(N=65):
    ctx.cap=2*N+1
    G=1-1/fmpq_series([Q(1,i+1) for i in range(ctx.cap)])
    s=[Q(0)]
    for j in range(1,ctx.cap):
        s.append(s[-1]+G[j]/j)
    prev=Q(0)
    cases=0
    shifted=0
    for n in range(1,N+1):
        mat = fmpq_mat(n+1,n+1,[(-s[i] if j==0 else -G[i+j]/(i+j))
                                  for i in range(n+1) for j in range(n+1)])
        const=mat.det()
        for i in range(n+1):
            mat[i,0]=1
        slope=mat.det()
        r=-const/slope
        assert slope>0 and s[n]<=r and r>prev
        prev=r
        for p in range(5,n+1):
            if n%p or any(p%a==0 for a in range(2,p)):
                continue
            m=n
            while m%p==0:
                m//=p
            if m==1:
                x=n*r
                assert x.q%p!=0 and (x.p-4*x.q)%p==0
                cases+=1
        if n>=5 and all(n%k for k in range(2,n)):
            p=n
            for m in sorted(set((3,4,p//2+1,p-1))):
                size=p-m+1
                alt=fmpq_mat(size,size,[(-s[m+i] if j==0 else -G[m+i+j]/(m+i+j))
                                        for i in range(size) for j in range(size)])
                val=alt.det()
                for i in range(size):
                    alt[i,0]=1
                z=-val/alt.det()
                assert (z-s[2*p-m]).q%p!=0
                combo=(r+4*p*z)/(1+4*p)
                assert combo.q%p!=0
                shifted+=1
        if n in [2,5,10,20,30,40,50,60]:
            print(n,round(log(int(r.q)),3),round(log(int(r.q))/n**2,4))
    print(N,cases,shifted,"checks passed")

if __name__ == '__main__':
    test()
