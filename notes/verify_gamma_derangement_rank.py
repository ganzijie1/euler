from math import comb, factorial, lcm
from flint import fmpq as R, fmpq_mat as Mat


def check(n,k,m):
    H=[R(0)]
    for j in range(1,n+k+1):
        H.append(H[-1]+R(1,j))
    Y=[]
    for j in range(n+1):
        w=comb(n,j)**2*factorial(j)*comb(j+k,j)
        c=2*H[n-j]+H[j+k]-2*H[j]
        Y.append(Mat([[int(j==0),w,j*w,j*j*w,w*c,j*w*c,j*j*w*c]]).transpose())
    C,G=Mat(7,7),Mat(7,7)
    a,b,d=k+1-2*n,n*n-2*n*(k+1),n*n*(k+1)
    for i in (1,4):
        G[i,i+1]=G[i+1,i+2]=C[i+2,i+2]=1
        G[i+2,i],G[i+2,i+1],G[i+2,i+2]=-d,-b,-a
    C[6,2]=2
    G[6,1],G[6,2],G[6,3]=-b,-2*a,-3
    zero=Mat(7,1)
    assert C*Y[0]==zero
    for j in range(n+1):
        assert C*(Y[j+1] if j<n else zero)+G*Y[j]==j*Y[j]
    D=lcm(*range(1,n+k+m+2))
    rows=[]
    for j in range(n+m+1):
        r=[]
        for i in range(m+1):
            r.extend((Y[j-i] if 0<=j-i<=n else zero).entries())
            for l in range(1,8):
                r[-l]*=R(factorial(i)*D**2,factorial(j))
                assert r[-l].q==1
        rows.append(r)
    assert Mat(rows).rank()==7*(m+1)
    L=7*m
    E,rank=Mat(rows[:L]).rref()
    piv=[next(i for i in range(E.ncols()) if E[j,i]) for j in range(rank)]
    free=next(i for i in range(E.ncols()) if i not in piv)
    sol=[R(0)]*E.ncols()
    sol[free]=1
    for j,i in enumerate(piv):
        sol[i]=-E[j,free]
    mult=lcm(*(int(R(t).q) for t in sol))
    p=[Mat([sol[7*i:7*i+7]])*(mult*factorial(i)) for i in range(m+1)]
    y=sum(Y,zero)
    ratio=y[4,0]/y[1,0]
    basis=[[0,-ratio.p,0,0,ratio.q,0,0]]
    for j in range(29):
        t=sum(p,Mat(1,7))
        assert ((t*y)[0,0]*R(D**2,factorial(L))).q==1
        if Mat(basis+[t.entries()]).rank()>len(basis):
            basis.append(t.entries())
        if len(basis)==7:
            assert (Mat(basis).det()*R(D**2,factorial(L))).q==1
            return j
        nxt=[Mat(1,7) for _ in range(len(p)+1)]
        for i,u in enumerate(p):
            nxt[i]+=u*C
            nxt[i+1]+=i*u+u*G
        p=nxt
    raise AssertionError


if __name__=="__main__":
    for m in range(1,10):
        n=max(6*m+11,8*m)
        print(n,m,[check(n,k,m) for k in (m,n,3*n)])
