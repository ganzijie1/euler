from flint import fmpz_mat
from math import comb,gcd,lcm
def denom(u,v,s,t):
 A=[[ (i+j+u+v+1)*comb(i+j+u+v,v) for j in range(t+1)] for i in range(s+1)]
 L=lcm(*sum(A,[]))
 W=fmpz_mat([[L//a for a in r] for r in A])
 B=fmpz_mat(W.transpose().hnf().tolist()[:s+1])
 return gcd(*map(int,B.transpose().solve(fmpz_mat([[L]]*(s+1))).entries()))
def g(u,v,j):
 return (u+v+j+1)*comb(u+v+j,v)*gcd(*(comb(j+u,i)*comb(j+v+1,j-i) for i in range(j+1)))

from random import Random
from sympy import primerange

def predicted(u,v,s,t):
    result = 1
    bound = u+v+t+1
    for p in primerange(2,bound+1):
        m = p
        while m <= bound:
            if max((t+1+v)//m-s//m, (u+t+1+v)//m-(u+s)//m)>v//m:
                result *= p
            m *= p
    return result

rng = Random(24)
for _ in range(3000):
    u,v,s,w = [rng.randrange(19) for _ in range(4)]
    t = s+w
    exact = denom(u,v,s,t)
    assert exact == predicted(u,v,s,t), (u,v,s,t)
    assert exact == lcm(*(g(u,v,j) for j in range(s,t+1))), (u,v,s,t)
print('Verified 3000 mixed Beta matrices.')

