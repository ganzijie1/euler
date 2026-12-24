"""Compute factorial-scaled coefficients by signed Stirling numbers."""
from math import factorial, gcd, lcm, log
from sympy import primerange


def val(x,p):
    assert x
    v = 0
    while not x%p:
        x //= p
        v += 1
    return v


def test(a,b,N):
    derivatives = [0]*(N+1)
    fact = [1]
    for j in range(1,N+1):
        fact.append(fact[-1]*j)
        if not j%2:
            k = j//2
            derivatives[j] += (1+j)*(6*b-2*a*k)*(-1)**k*(fact[j]//fact[k])
        if not j%3:
            k = j//3
            derivatives[j] -= (1+j)*6*b*(-1)**k*(fact[j]//fact[k])
    cases = []
    for p in primerange(5,N//2+1):
        if b%p==0:
            continue
        for k in range(1,N//(2*p)+1):
            l = k
            while l%p==0:
                l //= p
            if l>=p or (l==k and 2*l>=p) or k%3==0:
                continue
            if (1+2*k)*(6*b-2*a*k)%p:
                cases.append((p,k))
    required = {2*p*k for p,k in cases}
    data = {}
    row = [1]
    for n in range(1,N+1):
        row = [0]+[row[j-1]-(n-1)*row[j] for j in range(1,n)]+[1]
        if n in required:
            data[n] = sum(x*y for x,y in zip(row,derivatives))
    for p,k in cases:
        n=2*p*k
        assert val(data[n],p)-val(fact[n],p)==-2*k-val(fact[k],p)
    print(a,b,len(cases))


if __name__=="__main__":
    for a,b in [(0,1),(1,2),(3,5),(7,12)]:
        test(a,b,600)
