"""Compare interval criterion with integer lattice membership."""
from math import lcm
from sympy import Matrix, factorint
from sympy.matrices.normalforms import hermite_normal_form

def check(d, a, n):
    nums = range(a, a+n)
    den = lcm(*nums)
    rows = [[1]*n]+[[(den//i)**h for i in nums] for h in range(1,d+1)]
    mat = Matrix(rows)
    target = Matrix([1]+[0]*d)
    actual = hermite_normal_form(mat) == hermite_normal_form(mat.row_join(target))
    pred = all(q+sum(i%q==0 for i in nums)>=d+2
               for q in range(1,d+2) if len(factorint(q))<=1)
    assert actual == pred, (a,n,d,actual,pred)
    return actual

if __name__ == '__main__':
    tests = [check(d,a,n) for d in range(1,8) for a in [1,2,3,5,10,17,60,101]
             for n in range(d, (d+2)**2//4+2)]
    print(len(tests), 'verified,', sum(tests), 'feasible')
