"""Check the local construction and its CRT lift by exact arithmetic."""
from math import factorial, gcd, lcm, comb
from sympy import Matrix, primerange
from sympy.ntheory.modular import crt

def val(k,p):
    assert k
    r = 0
    while k%p == 0:
        k //= p
        r += 1
    return r

def row(n,d):
    # Direct integer products for e^x(1+x)^j and its parameter derivative.
    v = []
    w = []
    for j in range(d+1):
        a,b = 1,0
        u,z = 0,0
        for i in range(n+1):
            u += comb(n,i)*a
            z += comb(n,i)*b
            a,b = (j-i)*a,(j-i)*b+a
        v.append(u)
        w.append(z)
    return v+w

def check(N,d):
    m = N-2*d-1
    r = 2*d+2
    rows = [row(n,d) for n in range(N+d+1)]
    local = []
    mods = []
    expected = 1
    for p in primerange(2,N+1):
        mod = p**(1+val(factorial(N),p))
        mods.append(mod)
        if p<=d:
            s = (m+p-1)//p*p
            A = Matrix(rows[s:s+r])
            sol = A.inv(method="DM")[:,0]
            e = max(val(int(c.q),p) for c in sol)
            assert e>=2*val(factorial(d),p)-2*sum(p**i<=d for i in range(1,d+1))
            coords = [int(c.p)*pow(int(c.q),-1,mod)%mod for c in p**e*sol]
            assert any(c%p for c in coords)
            bound = max(0,val(factorial(s),p)-e)
        else:
            coords = [1]+[0]*(r-1)
            bound = val(factorial(N),p)
        expected *= p**bound
        local.append(coords)
    vec = [int(crt(mods,cs,symmetric=True)[0]) for cs in zip(*local)]
    common = gcd(*vec)
    vec = [c//common for c in vec]
    den = 1
    for n in range(N+1):
        num = sum(a*b for a,b in zip(rows[n],vec))
        fac = factorial(n)
        den = lcm(den,fac//gcd(fac,num))
    assert expected%den==0
    assert den*factorial(d)**2*lcm(*range(1,d+1))%factorial(m)==0
    return N,d,den,max(abs(c) for c in vec)

if __name__ == '__main__':
    for d in range(2,13):
        for N in (2*d+1,3*d,4*d,6*d+1):
            print(*check(N,d))
