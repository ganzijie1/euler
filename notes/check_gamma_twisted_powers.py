from sympy import symbols, Rational, bernoulli, factorial, Matrix, expand, Poly, zeta, pi


def vectors(m,n,N):
    s,t=symbols('s t')
    ys=symbols('y1:'+str(N+1))
    coords=(t,)+ys
    a=sum((zeta(2*j)/zeta(2)**j).simplify()*(s*t)**j/(2*j) for j in range(1,N+1))
    y=sum(v*s**j for j,v in enumerate(ys,1))
    def D(b):
        f=sum(2**(2*j+1)*bernoulli(2*j)*b**(2*j-1)*y**j/factorial(2*j)
              for j in range(N))
        p=Poly(-a.diff(t)*f,s)
        return Matrix([1]+[p.nth(i) for i in range(1,N+1)])
    u,v=D(m),D(n)
    X=(n*v-m*u)/(n-m)
    Y=v-u
    columns=[X]
    for j in range(N):
        columns.append(Y)
        Y=(Y.jacobian(coords)*X-X.jacobian(coords)*Y).applyfunc(expand)
    M=Matrix.hstack(*columns)
    assert all(M[i,j]==0 for j in range(1,N+1) for i in range(j))
    assert M.det().is_Rational and M.det()!=0
    assert Y==Matrix.zeros(N+1,1)
    print(m,n,N,M.det())


if __name__=='__main__':
    for m,n in [(1,2),(2,3),(Rational(1,2),Rational(1,3)),(1,-1)]:
        vectors(Rational(m),Rational(n),4)
