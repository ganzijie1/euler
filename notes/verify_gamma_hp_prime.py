from flint import fmpq as Q, fmpq_mat as M
from sympy import primerange
from math import gcd, lcm
from functools import reduce

def critical(m,eta,c):
    N = 3*m+2+eta
    R = 2*m+1
    H = [Q(0)]
    for j in range(1,N+1):
        H.append(H[-1]+Q(1,j))
    d = [H[R-i]-H[i]+2*H[i+eta]-H[N-i]-c for i in range(R+1)]
    t = M([[d[i] if i==j else Q(1,j-i) for j in range(R+1)] for i in range(R+1)])
    D = t.det()
    count = 0
    for p in primerange(m+4,N//2+1):
        if c.denominator%p==0: continue
        assert D and D.denominator%p**(R+1)==0 and D.denominator%p**(R+2)!=0
        count+=1
    return count
if __name__=='__main__':
    print(sum(critical(m,eta,c) for m in (8,12,16,20,24,28,32)
        for eta in (0,1) for c in (Q(577,1000),Q(-7,5))), 'prime checks')
