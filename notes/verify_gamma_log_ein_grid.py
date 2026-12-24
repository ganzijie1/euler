from math import gcd,lcm,factorial
from sympy import primerange
for L in range(2,101):
    D=lcm(*range(1,L+1))
    f=factorial(L)
    d=D*f
    coeff=[0]+[(-1)**(i-1)*(d//(i*factorial(i))) for i in range(1,L+1)]
    v=[sum(c*x**i for i,c in enumerate(coeff)) for x in range(L+1)]
    a=[]
    while len(v)>1:
        v=[y-x for x,y in zip(v,v[1:])]
        a.append(v[0])
    g=abs(a[-1])
    for j in range(L-1,0,-1):
        t=gcd(g,a[j-1])
        assert (D**3*j*(L-j))%(g//t)==0
        g=t
    assert d%g==0
    B=d//g
    assert B*D**2%f==0
    for p in primerange(2,L+1):
        if p**p>L:
            assert g%p!=0 or max(abs(c)%p for c in coeff)==0
            def val(x):
                k=0
                while x%p==0:
                    x//=p
                    k+=1
                return k
            assert val(B)==max(val(i*factorial(i)) for i in range(1,L+1))
print('verified orders 2 to 100')
