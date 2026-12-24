from functools import cache
from sympy import Matrix, Rational, bernoulli
from math import lcm


@cache
def h(n):
    return sum(Rational(1,k) for k in range(1,n+1))-Rational(1,2*n)


def val(x):
    if x == 0:
        return 999
    def v(t):
        t=abs(int(t))
        return (t & -t).bit_length()-1
    return v(x.p)-v(x.q)


def form(d,r,m):
    n = 2**d
    pairs = [(j,l) for j in range(1,r+1) for l in range(m)]
    @cache
    def moment(j,k):
        return bernoulli(2*k)/(2*k)*(Rational(d,4**(j*k))-(d+j))
    mat = Matrix([[moment(j,k+l) for j,l in pairs] for k in range(1,r*m+1)])
    sol = mat.inv(method='DM')[:,-1]
    norm = lcm(*(int(x.q) for x in sol))
    ts = hs = corr = Rational(0)
    for x,(j,l) in zip(sol*norm,pairs):
        ts += j*x*n**(2*l)
        hs += x*n**(2*l)*((d+j)*h(n)-d*h(2**j*n))
        corr -= x*sum(moment(j,l-b)*n**(2*b) for b in range(l))
    assert ts and val(hs/ts)==-d-2
    if m>1:
        assert val(corr/ts)==-(m-1).bit_length()
    if (m-1).bit_length()!=d+2:
        assert val((hs+corr)/ts)==-max(d+2,(m-1).bit_length())
    return (hs+corr)/ts, corr/ts


if __name__=='__main__':
    for r in range(1,5):
        for d in [1,3,5]:
            pts=[form(d,r,m) for m in range(1,11)]
            print(r,d, [val(y) for x,y in pts], [val(x) for x,y in pts])
