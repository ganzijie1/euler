from sympy import symbols, prod, Poly, QQ, Rational, factorial, binomial
x=symbols('x')

def run(m,a):
    d=m+a-1
    grid=range(2,d+3)
    P=Poly((2*x-1)*prod(2*a*x-2*h+1 for h in range(1,a+1)),x,domain=QQ)
    C=factorial(2*m)**2*(2*a)**(2*m)
    outputs=[[0]*m for j in range(m)]
    for b in grid:
        L=Poly(prod((x-k)/(b-k) for k in grid if k!=b),x,domain=QQ)
        Q=L.quo(P)
        R=[0]*m
        for j in range(m-1,0,-1):
            R[j]=Q.nth(j-1)/j
            Q-=Poly(R[j]*(x**j-(x-1)**j),x,domain=QQ)
        assert Q.is_zero
        vals=[sum(Rational(2,2*a*b-2*h+1) for h in range(1,a+1))-Rational(2,2*b-1)]
        vals.extend((a**k-1)*(b**k-(b-1)**k) for k in range(1,m))
        for j in range(1,m):
            coeff=P.eval(b)*R[j]
            assert (C*coeff).is_integer
            for k in range(m):
                outputs[j][k]+=coeff*vals[k]
    assert all(outputs[j][k]==(a**k-1 if j==k else 0) for j in range(1,m) for k in range(m))

if __name__=='__main__':
    for m in range(3,12):
        for a in range(2,m+1):
            run(m,a)
        print(m,'OK')
