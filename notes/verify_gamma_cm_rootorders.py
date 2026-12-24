from fractions import Fraction as Q
from itertools import product
from collections import Counter

def check(*terms):
    coefficients = Counter()
    for k,a,b in terms:
        coefficients[a*b] += k
        coefficients[a] -= k
        coefficients[b] -= k
        coefficients[1] += k
    assert not any(coefficients.values()), coefficients

grid = sorted({Q(i,j) for i in range(1,7) for j in range(1,7)})
for u,v,x in product(grid,repeat=3):
    check((1,u,x),(-1,u,x/v),(-1,v,u*x/v),(1,v,x/v))
    check((1,u*v,x),(-1,u,v*x),(-1,v,x),(1,u,v))
    check((1,1/u,x),(-1,u,1/u),(1,u,x/u))
print(len(grid)**3*3, 'rectangle identities OK')

