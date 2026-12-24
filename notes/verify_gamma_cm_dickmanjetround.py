from math import comb as C, factorial as f, lcm
from fractions import Fraction as Q
from random import Random
rng=Random(193)
def L(i):
    return sum(Q((-1)**j*C(i,j),f(j)) for j in range(i+1))
def cval(n,k):
    return C(n,k) if 0<=k<=n else 0
count=0
for s in range(0,25):
    r=s+1
    assert lcm(*(L(j).denominator for j in range(r)))==f(s)
    for b in [f(s)*i for i in range(-4,5)]:
        lam=1+((r*b*L(r)-1)%r)
        u=[b*L(j) for j in range(r+1)]
        u[r]-=lam/r
        assert all(x.denominator==1 for x in u)
        for j in range(r):
            err=-(j+1)*u[j+1]+2*j*u[j]-(j*u[j-1] if j else 0)
            assert err==(lam if j==s else 0)
    n=9*r+30
    for j in range(s,2*r+3):
        def a(k):
            return sum(C(n-j+k-i-1,k-i)*L(i) for i in range(k+1))
        M=(j+1)*a(j+1)
        v=[a(k) for k in range(j+1)]+[Q(0)]
        # polynomial in h after taking out t**(n-j)
        for k in range(j+2):
            val=(n-j+2*k)*v[k]-(n-j+k)*v[k-1] if k else (n-j)*v[k]
            if k<=j:val-=(k+1)*v[k+1]
            if k==j:assert val==M
            elif k==j+1:assert val==-M-sum(v)
            else:assert not val
        count+=1
    for _ in range(10):
        e=[Q(0)]*(n+1)
        for i in range(r,n-r-1):
            q=Q(rng.randint(-50,50),100)
            e[i]+=(i+1)*q
            e[i+1]-=(n-1-i)*q
        assert sum(e[j]/((n-j)*C(n,j)) for j in range(n))==0
        v=[(i-1)*e[i-1]-(n+2-i)*e[i-2]-(e[i] if i<=n else 0) for i in range(n+2)]
        assert not any(v[:r]+v[-r:])
        assert max(abs(v[r]),abs(v[-r-1]))<=(r+1)**2
        assert max(abs(v[r+1]),abs(v[-r-2]))<=n*(r+1)**2
print('boundary corrections',count,'rounding checks',250)
