"""Verify the mesh and offset from independent integer linear algebra."""
from flint import fmpz_mat
from math import lcm, gcd
from fractions import Fraction as F


def check(s, n):
    # R=(b-Q)/(1-x), constant term b. Remaining coefficients are integral.
    scale = lcm(*range(1, n+s+1))
    columns = [[scale//(i+j) for i in range(s+1)] for j in range(2,n+1)]
    mat = fmpz_mat(fmpz_mat(columns).hnf().tolist()[:s+1]).transpose()
    def solve(y):
        return mat.solve(fmpz_mat([[int(v*scale)] for v in y])).entries()
    direction = solve([1]*(s+1))
    assert all(int(x)==x for x in direction)
    assert gcd(*(int(x) for x in direction)) == lcm(*range(s+1,n+1))
    # Test C=2H_n and b=1
    target = 2*sum(F(1,j) for j in range(1,n+1))
    values = []
    d = 1
    for j in range(s+1):
        values.append(target-F(1,j+1))
        target += d-F(1,j+1)
        d = 1-(j+1)*d
    assert all(int(x)==x for x in solve(values))


for s in range(27):
    for gap in range(2,10):
        check(s,s+gap)
print('Verified 216 lattices and offsets.')

