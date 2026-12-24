from math import comb,log
from sympy import primerange
from flint import fmpq as Q,fmpq_mat as Mat,arb,ctx


def lp(D):
    powers=[]
    for p in primerange(2,D+2):
        r=p
        while r<=D+1:
            powers.append(r)
            r*=p
    rows=[]
    for q in powers:
        cols=[sum((-1)**(j-k)*comb(j,k)*(D+1-k)
                 for k in range((D+1)%q,j+1,q)) for j in range(1,D)]
        sign=1 if cols[0]<=0 else -1
        rows.append([sign*t for t in cols[1:]]+[-sign*cols[0]])
    n=D-2
    m=len(rows)
    basis=list(range(n,n+m))
    orig=Mat(rows)
    T=Mat([r[:-1]+[int(i==j) for j in range(m)]+[r[-1]] for i,r in enumerate(rows)])
    def pivot(h,j):
        v=T[h,j]
        for t in range(n+m+1):
            T[h,t]/=v
        for i in range(m):
            if i==h or not T[i,j]:
                continue
            v=T[i,j]
            for t in range(n+m+1):
                T[i,t]-=v*T[h,t]
        basis[h]=j

    def maximize(cost,dim):
        while True:
            coeff=[cost[t] for t in basis]
            gain=Mat([cost+[0]])-Mat([coeff])*T
            j=next((j for j in range(dim) if gain[0,j]>0),None)
            if j is None:
                return -gain[0,n+m],coeff
            _,_,h=min((T[i,n+m]/T[i,j],basis[i],i) for i in range(m) if T[i,j]>0)
            pivot(h,j)

    stage,_=maximize([0]*n+[-1]*m,n+m)
    if stage<0:
        return None
    for i in range(m):
        if basis[i]>=n:
            j=next((u for u in range(n) if T[i,u]),None)
            if j is not None:
                pivot(i,j)
    cost=[Q(1,(j-1)*comb(D,j-1)) for j in range(2,D)]+[0]*m
    value,dual= maximize(cost,n)
    point=[Q(0)]*n
    for i,j in enumerate(basis):
        if j<n:
            point[j]=T[i,n+m]
    witness=[sum(T[i,n+j]*dual[i] for i in range(m)) for j in range(m)]
    assert min(point)>=0 and orig*Mat([[x] for x in point+[-1]])==Mat(m,1)
    cert=Mat([witness])*orig
    assert all(cert[0,j]>=cost[j] for j in range(n))
    assert cert[0,n]==value==sum(x*c for x,c in zip(point,cost))
    return 1+Q.harmonic(D)-value,[(j+2,x) for j,x in enumerate(point) if x]


if __name__=='__main__':
    ctx.prec=128
    for d in range(5,53):
        v=lp(d)
        if v:
            a,z=v
            print(d,len(z),float(a),a.denominator.bit_length(),float((arb(a)-arb.const_euler())*6*d*d/log(d)))
