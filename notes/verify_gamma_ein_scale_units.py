"""Exact small tests of the rational lift counts and truncated unit character."""
from math import gcd
from sympy import primerange


def check_representatives(q, P, a, width):
    seen = [set() for _ in range(P)]
    modulus = q*P
    for t in range(1,a):
        inv = pow(t,-1,modulus)
        for y in range(1,width//a+1):
            if y%q and gcd(y,t)==1:
                u = (y*inv)%modulus
                seen[u%P].add(u)
    sizes = []
    visited = set()
    for r in range(1,P):
        if r%q==0 or r in visited:
            continue
        s = r
        count = 0
        while s not in visited:
            visited.add(s)
            count = max(count,len(seen[s]))
            s = 2*s%P
        sizes.append(count)
    return min(sizes)


def check_difference(q,P,b):
    # (x^(q-1)-1)/q, converted to the logarithm by the finite series.
    modulus = q**b
    def value(n):
        if n%P==0:
            return 0
        while n%q==0:
            n //= q
        z = (pow(n,q-1,q*modulus)-1)//q
        return sum((-q)**(i-1)*pow(z,i,modulus)*pow(i,-1,modulus)
                   for i in range(1,b+1))%modulus
    n = (b+1)*P
    top = P-1+b*(P-P//q)
    harmonic = sum(pow(i,-1,q) for i in range(1,b+1))%q
    expected = (-1)**b*q**(b-1)*harmonic%modulus
    row = [value(x) for x in range(2*n+1)]
    reduced = [(q*v-harmonic*(x%P==0))%(q*modulus) for x,v in enumerate(row)]
    reduced_degree = -1
    degree = -1
    for j in range(n):
        if reduced[0]:
            reduced_degree = j
        reduced = [(y-x)%(q*modulus) for x,y in zip(reduced,reduced[1:])]
        if j == top:
            assert row[0] == expected
        if j>top:
            assert not row[0]
        if row[0]:
            degree = j
        row = [(y-x)%modulus for x,y in zip(row,row[1:])]
    assert not any(row)
    bound = P-1+(b-1)*(P-P//q)
    if b>1 and P>q:
        assert reduced_degree == bound+P//q-P//(q*q)
    else:
        assert reduced_degree <= bound
    return degree


if __name__ == '__main__':
    tests = 0
    ratio = 1
    for q in primerange(17,81):
        for P in (q,q*q):
            width = 16*P
            for a in range(3,q):
                count = check_representatives(q,P,a,width)
                ratio = min(ratio,count*P/width)
                assert count >= 2
                tests += 1
    print('lift counts',tests,ratio,flush=True)
    for q in primerange(5,20):
        for P in (q,q*q):
            print('degrees',q,P,[check_difference(q,P,b)
                  for b in range(1,min(q-1,6))],flush=True)
