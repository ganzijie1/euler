from sympy import primerange
from math import comb
from check_gamma_gregory_logjet import direct


def lift(N,r,p,precision=8):
    M=p**precision
    # Column j records the log constraints of X^j(1-X)^r.
    w=[(-1)**i*comb(r,i)%M for i in range(r+1)]
    n=N-r
    rows=[]
    for q in primerange(2,N+1):
        row=[0]*n
        t=q
        while t<=N:
            for a in range(t,N+1,t):
                for j in range(max(1,a-r),min(n,a)+1):
                    row[j-1]+=w[a-j]
            t*=q
        rows.append([x%M for x in row])
    pivots={}
    for row in rows:
        mod=M
        while True:
            if mod==1:
                return None
            pos=next((i for i,x in enumerate(row) if x%p),None)
            if pos is None:
                mod//=p
                row=[x//p for x in row]
            elif pos in pivots:
                b,bmod=pivots[pos]
                mod=min(mod,bmod)
                z=row[pos]
                row=[(x-z*y)%mod for x,y in zip(row,b)]
            else:
                inv=pow(row[pos],-1,mod)
                pivots[pos]=([x*inv%mod for x in row],mod)
                break
    v=[1]*n
    for i,(row,_) in sorted(pivots.items()):
        v=[(x-v[i]*y)%p for x,y in zip(v,row)]
    return any(v)


if __name__=='__main__':
    for p,N in [(19,30),(19,32),(59,82),(59,84)]:
        assert lift(N,p,p)==bool(direct(N,p)%p)
    limit=450
    primecount=[0]*(limit+1)
    for q in primerange(2,limit+1):
        primecount[q]=1
    for j in range(1,limit+1):
        primecount[j]+=primecount[j-1]
    counts={True:0,False:0,None:0}
    for p in primerange(13,limit):
        for k in range(1,limit//p+1):
            for h in range(k):
                r=k*p-h*(p-1)
                N=k*p+1
                while N<=limit and N-r-primecount[N]<2:
                    N+=1
                if N>limit or N>=(k+1)*p or p<=2*(N**.5+1) or 2*r<=N:
                    continue
                ok=lift(N,r,p)
                if ok is None:
                    ok=lift(N,r,p,24)
                counts[ok]+=1
                if not ok:
                    print(N,r,p,ok,flush=True)
    print(counts)
