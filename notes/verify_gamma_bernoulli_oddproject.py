from fractions import Fraction
from math import comb
from functools import lru_cache


@lru_cache(None)
def moment(a, h, r):
    if r:
        return moment(a, h, r-1) - moment(a+2, h, r-1)
    return sum(Fraction(comb(h, i), a+i) for i in range(h+1))


def check(a, K, b):
    H = K+b
    lhs = 0
    for j in range(b+1):
        for i in range(j+1):
            lhs += (comb(H+b-j, b-j)*comb(j, i)*comb(a-1+i, j)
                    * moment(a+i-j, K, b))
    assert lhs == 2**b*moment(a, H, 0)
    assert (a+H)*moment(a, H, 0)+(a-1)*moment(a-1, H, 0) == 2**(H+1)
    assert (a*moment(a, K, b)+K*moment(a+1, K, b)
            == (a+K+2*b+2)*moment(a+2, K, b))


if __name__ == '__main__':
    count = 0
    for m in range(2, 32):
        for r in range(1, m+1):
            for start in (2*m+1, 4*m+2):
                check(start, 2*m+2, r)
                count += 1
    print(count, 'exact projection and recurrence checks passed')
