from math import gcd, lcm, factorial, comb, ceil, log
from fractions import Fraction as F
from sympy import primerange
from verify_gamma_tree_probability import values

def bezout(seq):
    g=seq[0]
    v=[1]
    for x in seq[1:]:
        h=gcd(x,g)
        t=pow(g//h,-1,x//h)
        v=[t*a for a in v]+[(h-t*g)//x]
        g=h
    return g,v

def check(n):
    y=ceil(log(n)**2)
    D=range(2,y+1)
    G=lcm(*(gcd(*(d**l-1 for d in D)) for l in range(1,n)))
    L=G*factorial(n)*(100*y)**n*(n*y)**(2*n)
    X={d:[0]*n for d in D}
    for l in range(1,n):
        q=[d**l-1 for d in D]
        g,v=bezout(q)
        z=[a*(L//g)%q[0] for a in v]
        z[0]+=(L-sum(r*s for r,s in zip(q,z)))//q[0]
        assert sum(r*s for r,s in zip(q,z))==L
        for d,a in zip(D,z):
            X[d][l]=a*d**l
    # W[m][j] includes n! in its normalization.
    W=[[0]*(n+1)]
    for m in range(1,n+1):
        W.append([(-1)**(m-j)*j**m*comb(m,j)*(factorial(n)//factorial(m)) if j<=m else 0 for j in range(n+1)])
    C=[[0]*n for _ in range(n)]
    b=[1]
    for m in range(1,n):
        C[m][1:m+1]=[m*x for x in b]
        b=[a-m*z for a,z in zip(b+[0],[0]+b)]
    Z=[[sum(C[m][l]*(W[m][j]-W[n][j]) for m in range(1,n)) for j in range(n+1)] for l in range(n)]
    Q=L*factorial(n)
    wt=[0]*(n*y+1)
    wt[1]=Q
    def change(d,l,x):
        for j in range(1,n+1):
            wt[d*j]+=x*Z[l][j]
            wt[j]-=x*Z[l][j]
    for d in D:
        for l in range(1,n):
            change(d,l,X[d][l])
    count=0
    for d in range(y,2,-1):
        mod=1
        u=[0]*n
        for p in primerange((d-1)*n+1,d*n+1):
            j0=(p+d-1)//d
            for l in range(1,n):
                coeff=d**l*(2**l-1)*sum(Z[l][j0:])%p
                if coeff:
                    break
            assert coeff
            residue=sum(sum(wt[k*p:])*pow(k,-1,p) for k in range(1,n*y//p+1))
            r=(-residue*pow(coeff,-1,p))%p
            for k in range(1,n):
                u[k]+=mod*(((r if k==l else 0)-u[k])*pow(mod,-1,p)%p)
            mod*=p
            count+=1
        for l in range(1,n):
            change(d,l,d**l*(2**l-1)*u[l])
            change(2,l,-2**l*(d**l-1)*u[l])
    assert sum(wt)==Q
    for l in range(1,n):
        assert sum(F(wt[j],j**l) for j in range(1,n*y+1))==0
    for p in primerange(2,n*y+1):
        h=p
        total=0
        while h<=n*y:
            total+=sum(wt[h::h])
            h*=p
        assert total==0
    B=sum(F(sum(wt[j:]),j) for j in range(1,n*y+1))
    assert all(B.denominator%p for p in primerange(2*n+1,n*y+1))
    assert abs(B/Q-list(values(n))[-1][1])<F(1,10**n)
    return count

if __name__=='__main__':
    print(sum(check(n) for n in range(6,43,2)))
