from math import comb,prod,isqrt
from sympy import primerange
from bisect import bisect_right
def check(n):
    primes=list(primerange(2,n+1))
    rows=[comb(n-1,a-1) for a in range(1,n+1)]
    hits=0
    for q in primes:
        if q*q<=n:continue
        I=sorted((min(a-1,n-a),a) for a in range(q,n+1,q))
        for j in range(len(I)-1):
            m,a=I[j]
            l=I[j+1][0]
            left=bisect_right(primes,max((n-1)//2,n-1-l))
            right=bisect_right(primes,n-1-m)
            for u in primes[left:right]:
                assert rows[a-1]%u
                assert all(rows[b-1]%u==0 for d,b in I[j+1:])
                hits+=1
    return hits
if __name__=='__main__':
    print(sum(check(n) for n in range(101,601)))
