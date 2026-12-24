from flint import fmpq as Q,fmpq_mat as Mat
from verify_gamma_bessel_five import P
from verify_gamma_bessel_basis import triple

p=41
assert Mat([list(triple(n,True)) for n in range(5)]).det()==134400
assert all(sum(v*triple(i,True)[j] for i,v in enumerate(P(0)))==0 for j in range(5))
assert [i for i in range(p) if not P(i)[5]%p]==[18,19,36,37]
assert P(-4)[4]==0
y=[Q(0)]*5
for n in range(2*p):
    x=n+3
    v=P(n)
    y.append(((-1)**n*(x**3-6*x)-sum(a*b for a,b in zip(v,y[n:])))/v[-1])
def red(a):
    return int(a.p)*pow(int(a.q),-1,p)%p
print([[red(p*y[i*p+j]) for j in range(2)] for i in range(1,3)])
assert [red(p*(y[2*p+j]-Q(3,2)*y[p+j])) for j in range(2)]==[2,19]
for n in range(2*p,2*p*p):
    x=n+3
    v=P(n)
    y.append(((-1)**n*(x**3-6*x)-sum(a*b for a,b in zip(v,y[n:])))/v[-1])
assert [red(p*p*y[p*p*j]) for j in (1,2)]==[19,10]
print('OK')
