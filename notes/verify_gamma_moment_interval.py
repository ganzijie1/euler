from flint import arb,ctx
from math import factorial as fac,comb


def track(N):
    ctx.prec=12*N+256
    m=[1]+[fac(k-1)+2*fac(2*k+1)-2*fac(2*k-1) for k in range(1,N+1)]
    w=[sum(arb(comb(4,i)*fac(2*k+i))/2**(2*k+i+1) for i in range(5)) for k in range(2*N+1)]
    rows=[]
    u,v=[],[]
    a=b=c=arb(0)
    last=None
    for i in range(N+1):
        row=[]
        for j,r in enumerate(rows):
            row.append((w[i+j]-sum(x*y for x,y in zip(row,r)))/r[-1])
        d=w[2*i]-sum(x*x for x in row)
        assert d>0,i
        u.append((int(i==0)-sum(x*y for x,y in zip(row,u)))/d.sqrt())
        v.append(((-2 if i==0 else -m[i])-sum(x*y for x,y in zip(row,v)))/d.sqrt())
        row.append(d.sqrt())
        rows.append(row)
        a+=u[-1]**2
        b+=u[-1]*v[-1]
        c+=v[-1]**2
        if not i:
            continue
        X,Y=(1,0),(0,1)
        def dot(x,y):
            return c*(x[0]*y[0])-b*(x[0]*y[1]+x[1]*y[0])+a*(x[1]*y[1])
        while True:
            if dot(Y,Y)<dot(X,X):
                X,Y=Y,X
            z=dot(X,X)
            assert dot(Y,Y)>z,i
            q=dot(X,Y)/z
            if abs(q)*2<1:
                break
            k=int((q+arb(1)/2).floor().unique_fmpz())
            Y=(Y[0]-k*X[0],Y[1]-k*X[1])
        if X!=last or i==N:
            print(i,X,Y,(z*z/(a*c-b*b)).str(12),flush=True)
        last=X


if __name__=='__main__':
    track(140)
