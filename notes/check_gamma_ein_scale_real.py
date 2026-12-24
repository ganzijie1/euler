from fractions import Fraction as F
from math import comb,lcm
from flint import fmpz_mat, fmpq_mat, fmpq
from sympy import primerange

def weights(d):
    w=[F(0) for _ in range(2*d)]
    w[0]=1
    c=[F(1)]
    for j in range(1,d):
        c=[a-b/j for a,b in zip(c+[F(0)],[F(0)]+c)]
        h=-sum(c[k]/(2**k-1) for k in range(1,j+1))
        for i in range(j+1):
            t=h*(-1)**i*comb(j,i)
            w[i]-=t
            w[2*i+1]+=t
    return w

def test(d):
    n=2*d
    w=weights(d)
    rows=[]
    for j in range(4,n+1):
        for a in range(2,j):
            if j%a: continue
            u=[0]*n
            u[0]=u[j-1]=1
            u[a-1]-=1
            u[j//a-1]-=1
            rows.append(u)
            break
    M=fmpz_mat([[comb(j,k) for k in range(1,d)] for j in range(1,n+1)])
    R=fmpz_mat(rows)
    H,T=(R*M).hnf(transform=True)
    B=T*R
    target=fmpz_mat([[1]+[0]*(n-1)])
    coef=fmpq_mat(H.tolist()[:d-1]).transpose().solve(fmpq_mat(-target*M).transpose()).transpose()
    D=lcm(*(int(x.q) for x in coef.entries()))
    x=target*D+fmpz_mat([[int(y*D) for y in coef.entries()]])*fmpz_mat(B.tolist()[:d-1])
    K=fmpz_mat(B.tolist()[d-1:]).lll()
    z=fmpq_mat([[fmpq(y.numerator,y.denominator)*D for y in w]])
    a=fmpq_mat(K*K.transpose()).solve(K*(z-x).transpose())
    b=fmpz_mat([[int((2*t.p+t.q)//(2*t.q)) for t in a.entries()]])
    x+=b*K
    assert sum(x.entries())==D and (x*M).is_zero()
    assert sum(z.entries())==D and not any((z*M).entries())
    for p in primerange(2,n+1):
        def val(t):
            return 0 if t%p else 1+val(t//p)
        v=fmpz_mat([[val(j)] for j in range(1,n+1)])
        assert (x*v).is_zero() and not any((z*v).entries())
    eta=sum(abs(t) for t in (fmpq_mat(x)-z).entries())/D
    print(d,D,int(eta.p)/int(eta.q),sum(int(abs(t)) for t in x.entries())/D,flush=True)

if __name__=='__main__':
    for d in (8,12,16,20,24,32,40,50,60):
        test(d)
