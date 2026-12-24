from flint import fmpq as Q
from math import comb
from sympy import primerange


def order(x,p):
    r = 0
    while x % p == 0:
        x //= p
        r += 1
    return r


def check(n):
    h = [Q(1)]
    for i in range(1,2*n+3):
        h.append(-sum(h[j]/(i-j+1) for j in range(i)))
    tests = 0
    sums = 0
    total = Q(0)
    vals = []
    for j in range(4,2*n+3,2):
        m = 48*sum(comb(j-3,i-3)*2**(i-3)*(-1)**(j-i)*h[i]/i
                   for i in range(3,j+1))
        assert m > 0
        vals.append(m)
        total += m
        for p in primerange(5,j+2):
            b = j//p
            if p>=7 and b and p*p>j and j<(b+1)*(p-1):
                assert order(int(total.q),p)==b+1
                sums += 1
            if j%(p-1)==0 and (j-1)%p and (j-2)%p:
                assert order(int(m.q),p)==j//(p-1)+order(j,p)
                tests += 1
    print(vals[:4],tests,sums)
    for k in range(n-1):
        vals = [a-b for a,b in zip(vals,vals[1:])]
        assert min(vals)>0


if __name__ == '__main__':
    check(240)
