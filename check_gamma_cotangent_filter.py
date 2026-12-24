from math import comb
from sympy import primerange


def check(limit):
    count = sharp = 0
    for L in range(2,limit+1):
        tail = 0
        w = [0]*(L+1)
        for i in range(L,0,-1):
            tail += comb(L,i)
            w[i] = tail if i%2 else -tail
        for p in primerange(3,L+1):
            for d in range(L-p+1):
                k = (L-d-1)//(p-1)
                diff = sum(w[i]*comb(i,d) for i in range(p,L+1,p))
                diff -= sum(w[i]*comb(i*p,d) for i in range(1,L+1))
                assert diff%p**k == 0
                count += 1
                sharp += int(diff%p**(k+1)!=0)
    print(count,sharp)


if __name__ == '__main__':
    check(56)
