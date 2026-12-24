from fractions import Fraction as Q
from math import factorial, lcm, prod
N = 220
def v(m,p):
    s = 0
    while m and m%p==0:
        m //= p
        s += 1
    return s

primes = [p for p in range(3,N+1,2) if all(p%k for k in range(2,p))]
a = [Q(0),Q(1)]
e = [Q(1)]
trials = 0
da = dc = bound = 1
for i in range(1,N):
    e.append(sum(j*a[j]*e[i-j] for j in range(1,i+1))/i)
    n = i+1
    a.append(sum(a[j]*e[n-j] for j in range(1,n))/i)
    b = a[-1]*2**i
    da = lcm(da,a[n].denominator)
    dc = lcm(dc,(n*a[n]).denominator)
    bound *= (4 if i%2==0 else 1) * (i>>v(i,2))*prod(p for p in primes if i%p==0)
    assert da==dc==bound
    assert b.denominator%2 and v(b.numerator,2)==v(n,2)
    u = n*a[n]/((n-1)*a[n-1])
    assert u.denominator%((n-1)**2)==0
    d = a[-1].denominator
    for p in primes:
        if p>n:break
        h = v(factorial(n),p)+i//p
        assert v(d,p)<=h
        if i%p==0:
            assert v(d,p)==h
            trials+=1
print('order, exact odd prime cases, last root',N,trials,float(a[-1])**(-1/N))

