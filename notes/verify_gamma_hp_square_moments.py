from flint import arb,ctx
from math import comb, factorial
ctx.prec=2400
g=arb.const_euler()
e=arb(1).exp()
H=arb(0)
q0,q1=1,2
p0,p1=arb(0),arb(1)
u=[-g,p1-2*g]
for n in range(1,1500):
    p0,p1=p1,2*(n+1)*p1-n*n*p0+arb(1-n)/(n+1)
    q0,q1=q1,2*(n+1)*q1-n*n*q0
    u.append((p1-g*q1)/factorial(n+1))
x=arb(0)
for k in range(9):
    x+=arb((-1)**k)/factorial(k)
    a=factorial(k)*(2*x-e*x*x)
    b=sum(comb(n,k)*u[n] for n in range(k,len(u)))
    print(k,((a-b)/max(1,abs(a))).str(6))
    assert abs((a-b)/max(1,abs(a)))<arb('1e-11')
