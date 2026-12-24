from flint import fmpq as Q
from math import log, lcm


def order(n):
    k = 0
    while n%3 == 0:
        k += 1
        n //= 3
    return k


if __name__ == "__main__":
    A,B = Q(1),Q(1,2)
    fact, prev = 0,1
    for n in range(1,5001):
        a = A+B
        extra = 1+2*order(n) if n%2 else 0
        assert a.p == 3**(n-1+fact+extra)*(a.p//3**(n-1+fact+extra))
        assert (a.p//3**(n-1+fact+extra))%3
        assert a.q%3
        if n in [100,1000,5000]:
            print(n,log(int(a.q))/n,log(lcm(prev,int(a.q)))/n)
        prev = int(a.q)
        A *= Q(3*n,3*n+1)
        B *= Q(3*n,3*n+2)
        fact += order(n)
