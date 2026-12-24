from verify_gamma_bernoulli_inverse import inverse,vp
from flint import fmpq as Q
from math import log,comb
from sympy import primerange


def scan(M):
    a=inverse(M)
    for m in [16,24,32,48,64,96,128,160,192,210,256]:
        if m>M:
            break
        fs=[]
        d=Q(0)
        for n in range(1,4*m+1):
            d+=Q(1,n)
            if n<2*m:
                continue
            u=Q(1,n*n-1)
            t=d-Q(1,2*n)
            for k in range(1,m+1):
                t+=(-1)**(k-1)*a[k]*u
                u*=Q(2*k*(2*k+1),n*n-(k+1)**2)
            fs.append(t)
        good=[]
        for p in primerange(2,m+1):
            if 2*m%(p-1):
                continue
            ok=True
            for n,t in enumerate(fs,2*m):
                u=Q(comb(2*m,m),2*m*comb(n+m,m)*comb(n-1,m))
                target=vp(u.p,p)-vp(u.q,p)-2*m//(p-1)
                if vp(t.p,p)-vp(t.q,p)!=target:
                    ok=False
                    break
            if ok:
                good.append(p)
        print(m,round(min(log(int(t.q)) for t in fs)/m,3),good,flush=True)


if __name__=='__main__':
    scan(256)
