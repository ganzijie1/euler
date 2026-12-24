from fractions import Fraction as Q
from math import factorial

N = 117
a = [Q(0),Q(1)]
e = [Q(1)]
for i in range(1,N):
    e.append(sum(j*a[j]*e[i-j] for j in range(1,i+1))/i)
    a.append(sum(a[j]*e[i+1-j] for j in range(1,i+1))/i)
def mul(x,y):
    return [sum(x[i]*y[n-i] for i in range(n+1)) for n in range(N+1)]
b = [i*u for i,u in enumerate(a)]
f = [Q(1,factorial(i)) for i in range(N+1)]
tests = 0
for c,d in [(1,2),(2,3),(Q(1,2),Q(2,3))]:
    for x,y in [(a,a),(b,b),(mul(a,b),b)]:
        xy = mul([v*c**i for i,v in enumerate(x)],[v*d**i for i,v in enumerate(y)])
        h = mul(f,xy)
        for p in (5,7,11,13,17,19,23,29,31):
            for r in range(min(8,p)):
                for q in range(1,(N-r)//p+1):
                    u = factorial(p*q)*p**q*h[p*q+r]
                    v = sum(f[r-i-j]*x[i]*c**i*y[j]*d**j*(c*i+d*j)**q
                        for i in range(r+1) for j in range(r-i+1))
                    assert (u-v).numerator%p == 0 and (u-v).denominator%p
                    tests += 1
print(tests)
