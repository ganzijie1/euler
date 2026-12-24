from verify_gamma_bessel_five import step, reduce, X, Mat
from math import gcd
from itertools import combinations

v = [0,1,-4,8,-12,16,-20]
M = Mat([[int(i==0)+4*(-1)**i,v[i]+v[i+2],v[i+1]+v[i+3]+v[i+2]] for i in range(4)])
M[2,2] += 1
M[3,1] += 1
M[3,2] -= 3
minors = [Mat([[M[i,j] for j in range(3)] for i in rows]).det() for rows in combinations(range(4),3)]
assert minors == [5,1,-21,12]
for n in range(1,42):
    A=Mat([reduce(n+1,(X+n+1)**2*X**i) for i in range(4)])
    B=Mat([reduce(n,(X-n-1)**2*X**i) for i in range(4)])
    assert A.det()==B.det()==(n+1)**4
    T=step(n)
    assert T[0,2]*T[1,3]-T[0,3]*T[1,2]==16
print('41 interpolation points OK')
C = [-8,9,-12,16]
assert Mat([[M[i,j] for j in range(3)] + [C[i]] for i in range(4)]).det() == -1
print('four columns OK')


