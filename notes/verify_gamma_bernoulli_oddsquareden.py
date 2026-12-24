from math import isqrt
from sympy import primerange
from verify_gamma_bernoulli_oddsquare import data


def check(m):
    rows = [data(m-2*l) for l in range(3)]
    b = max(rows[0][0])
    H = isqrt(m)
    tests = 0
    for l,(C,U) in enumerate(rows):
        top = b-6*l
        c = [C[top-2*i] for i in range(H+1)]
        B = top+m-2*l
        D = top-m+2*l-1
        for i in range(H):
            num = (m-2*l-i)*(B-m+2*l-i)*(D-2*i)*(D-2*i-1)
            den = (B-2*i)*(B-2*i-1)*(D-i)*(i+1)
            assert c[i+1]*den == -num*c[i]
        tail = 0
        for h in range(H):
            j = h-6*l
            if j >= 0:
                tail += sum(c[i]*c[j-i] for i in range(j+1))
                assert tail
            lo = b*b-2*b*(h+1)+(h+1)**2
            hi = b*b-2*b*h
            assert lo > b*b//2
            assert sum(w for n,w in U.items() if n > lo) == -tail
            assert not any(lo < n < hi for n in U)
            for p in primerange(lo+1,hi):
                assert (-tail % p) == (sum(w for n,w in U.items() if n > p) % p)
                tests += 1
    return tests


if __name__ == '__main__':
    print(sum(check(m) for m in (25,32,49,64,81,100,121,144)))
