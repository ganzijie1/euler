"""Direct modular coefficient checks for the reduced two-scale system."""
from flint import nmod_mat
from math import comb


def run(m,ell,p=1000000007):
    limit=18*m+30
    H=[0]
    invfac=[1]
    for i in range(1,limit+1):
        H.append((H[-1]+pow(i,-1,p))%p)
        invfac.append(invfac[-1]*pow(i,-3,p)%p)
    def entry(i,n):
        a=pow(n,i,p)
        return a, (3*a*H[n]-(i*pow(n,i-1,p) if i else 0))%p
    def column(n):
        v=[0]*18
        for r in range(n+1):
            t=n-r
            w=invfac[r]*invfac[t]*pow(8,t,p)%p
            for i in range(3):
                a,b=entry(i,r)
                for j in range(3):
                    c,d=entry(j,t)
                    v[3*i+j]+=w*a*c
                    v[9+3*i+j]+=w*((ell+1)*b*c-ell*a*d)
        return [x%p for x in v]
    Y=[column(n) for n in range(limit)]
    for n in range(limit):
        for offset in [0,9]:
            for i in range(3):
                for j in range(3):
                    h=offset+3*i+j
                    a=Y[n][h+3] if i<2 else (Y[n-1][h-6] if n else 0)
                    b=Y[n][h+1] if j<2 else (8*Y[n-1][h-2] if n else 0)
                    c=Y[n][h-9] if offset else 0
                    assert (n*Y[n][h]-a-b-c)%p==0
    rows=[sum((Y[n-i] if n>=i else [0]*18 for i in range(m+1)),[])
          for n in range(18*m)]
    base=nmod_mat(rows,p).rank()
    z=pow(8,ell,p)
    probe=[[int(i==j)*pow(z,t,p) for t in range(m+1) for i in range(18)]
           for j in range(18)]
    extra=nmod_mat(rows+probe,p).rank()-base
    print(m,ell,base,extra,flush=True)
    assert extra==18


if __name__=='__main__':
    for m in range(1,10):
        run(m,m+2)
