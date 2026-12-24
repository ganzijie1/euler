from verify_gamma_cm_positive import column, tags
from flint import fmpq as Q, fmpq_mat as Mat

def solve(n,grid=8,pade=True,joint=False):
    T=list(tags(n))
    T.extend((4,r,i,grid) for r in range(2,(n+1)//2+1) for i in range(-grid,grid+1))
    if pade:
        T.extend((kind,r,i,n-1-r-i) for kind in (5,6) for r in range(1,n) for i in range(n-r))
    cols=[]
    for t in T:
        col=column(n,*t)
        if joint:
            r=(len(col)-2)//2
            col=col[:2]+[2*a+b for a,b in zip(col[2:2+r],col[2+r:])]
        c=[Q(v.numerator,v.denominator) for v in col]
        scale=max(abs(c[0]),abs(c[1]),Q(1,10**100))
        cols.append([v/scale for v in c])
    m=len(cols[0])-1
    N=len(T)
    for sign in (1,-1):
        rhs=Mat([[sign]]+[[0]]*(m-1))
        data=cols+[[0]+[(sign if i==0 else 1)*int(i==j) for i in range(m)] for j in range(m)]
        cost=[c[0] for c in data]
        X=Mat([c[1:] for c in data]).transpose()
        basis=list(range(N,N+m))
        for phase in range(2):
            f=[0]*N+[1]*m if phase==0 else cost
            seen=set()
            bland=False
            for it in range(5000):
                key=tuple(basis)
                if key in seen:
                    bland=True
                seen.add(key)
                B=Mat([data[i][1:] for i in basis]).transpose()
                inv=B.inv()
                v=inv*rhs
                assert all(v[i,0]>=0 for i in range(m))
                y=Mat([[f[i] for i in basis]])*inv
                yc=y*X
                neg=[(f[i]-yc[0,i],i) for i in range(N) if f[i]<yc[0,i]]
                if not neg:
                    if phase==0:
                        assert (y*rhs)[0,0]==0
                        for k in range(m):
                            if basis[k]>=N:
                                row=(Mat([[int(i==k) for i in range(m)]])*inv)*X
                                basis[k]=next(i for i in range(N) if row[0,i])
                                break
                        else:
                            break
                        continue
                    assert all(k<N for k in basis)
                    val=(y*rhs)[0,0]
                    assert B*v==rhs and val==sum(v[j,0]*cost[i] for j,i in enumerate(basis))
                    print(n,sign,it,float(-sign*val),sum(T[i][0]==4 for i in basis),sum(T[i][0]>=5 for i in basis),basis,flush=True)
                    break
                enter=(neg[0] if bland else min(neg))[1]
                dv=inv*Mat([data[enter][1:]]).transpose()
                pivot=min((v[i,0]/dv[i,0],basis[i],i) for i in range(m) if dv[i,0]>0)[2]
                basis[pivot]=enter
            else:
                raise RuntimeError('pivot limit')

if __name__=='__main__':
    for n in (12,16,20,24):
        solve(n)
