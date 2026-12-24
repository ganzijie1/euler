"""Check the cyclotomic Fourier filter via polynomial arithmetic mod 2^k."""
from math import gcd


def multiply(a,b,q,n):
    acc = [0]*(2*q-1)
    for i,u in enumerate(a):
        for j,v in enumerate(b):
            acc[i+j] += u*v
    for i in range(2*q-2,q-2,-1):
        for j in range(i-q+1,i+1):
            acc[j] -= acc[i]
    return [x%n for x in acc[:q-1]]


def log_odd(q,k):
    n = 2**k
    # X/(1-X) at nontrivial q-th roots
    x = [(q-1-i)*pow(q,-1,n)%n for i in range(q-1)]
    x[0] -= 1
    v = [1]+[0]*(q-2)
    total = [0]*(q-1)
    for j in range(1,2*k+4):
        v = multiply(v,x,q,n)
        h = j & -j
        factor = (-2)**(j-1)//h*pow(j//h,-1,n)
        total = [(s+factor*y)%n for s,y in zip(total,v)]
    return total


def check(q,k):
    n = 2**k
    log = log_odd(q,k)
    count = 0
    for a in range(1,q):
        if gcd(a,q)>1:
            continue
        M = a*n
        # Sum (1-zeta^M)*log_odd(zeta) over all nontrivial roots
        aggregate = q*(log[0]-(log[-M%q] if (-M%q)<q-1 else 0))
        odd = sum(pow(j,-1,n) for j in range(1,M//q+1,2))
        assert (aggregate-odd)%n==0,(q,k,a)
        count += 1
    return count


if __name__=='__main__':
    print(sum(check(q,k) for q in range(3,26,2) for k in range(3,13)))
