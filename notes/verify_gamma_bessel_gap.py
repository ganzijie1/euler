from verify_gamma_bessel_five import step,Mat
from flint import fmpz

def scaled(x):
    return [[x*(8*x*x-4*x+1), -4*(3*x*x-2*x+1), -4, 4],
            [-4*x**4, x*(8*x*x+1), -4*x*x, 0],
            [4*x**4, -4*x**3*(x+2), x*(8*x*x+4*x+1), -4*x*x],
            [4*x**5*(x-2),16*x**4,-4*x*x*(3*x*x+2*x+1),x*(8*x*x+1)]]

A=Mat([[8,-12,0,4],[-4,8,-4,0],[0,-4,8,-4],[4,0,-12,8]])
assert A*A==16*A
for x in range(2,43):
    assert Mat(scaled(x))==step(x-1)*x
w=list(map(fmpz,[5,-4,4,-4]))
for x in range(2,5002):
    assert w[0].gcd(w[1])==1
    nxt=[sum(a*b for a,b in zip(row,w)) for row in scaled(x)]
    assert all(u%x==0 for u in nxt)
    w=[u//x for u in nxt]
print('exact gcd checked through 5000')

