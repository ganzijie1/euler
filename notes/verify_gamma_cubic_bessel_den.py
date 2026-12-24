from math import factorial as fac, prod, comb, lcm, gcd
from fractions import Fraction as F
from sympy import Matrix, factorint


def newton(vals):
    out=[]
    while vals:
        out.append(vals[0])
        vals=[y-x for x,y in zip(vals,vals[1:])]
    return out


def derivatives(coeffs,t):
    out=[]
    for i in range(3):
        out.append(sum(c*comb(t,k) for k,c in enumerate(coeffs)))
        coeffs=[sum(F((-1)**(j+1),j)*coeffs[k+j]
                    for j in range(1,len(coeffs)-k)) for k in range(len(coeffs)-1)]
    return out


def tests(x):
    N=4*x
    m=N//6
    D=3*m+2
    E=fac(m)**3*lcm(*range(1,6*m+7))**15
    H=[F(0)]
    for n in range(1,N+1):
        H.append(H[-1]+F(1,n))
    rows=[]
    for power in range(6):
        v=[F((-1)**D*i**power*prod(i-k for k in range(D+1,6*m)),
             fac(i)*fac(D-i)) for i in range(D+1)]
        u=newton([-H[n]*sum(v[i]*comb(n,i) for i in range(n+1))
                  for n in range(D+1)])
        # Expand in the repeated-node Newton basis by evaluating the residual jets.
        blocks=[]
        for j in range(m+1):
            out=[]
            for coeffs in [u,v]:
                a=coeffs[:]
                for i in range(3*j+3):
                    # Synthetic division in the binomial basis by t-floor(i/3).
                    c=sum(y*comb(i//3,k) for k,y in enumerate(a))
                    if i>=3*j:
                        out.append(c)
                    b=[F(0)]*(len(a)-1)
                    for k in range(len(a)-1,0,-1):
                        b[k-1]=(a[k]-(k-i//3)*(b[k] if k<len(b) else 0))/k
                    a=b
            blocks.append(out)
        # U has its own coefficients. Correct them by the contribution from
        # F'_j Q_j/3, evaluated at integer points, then convert back.
        def adjust(n):
            return sum(prod((n-i)**3 for i in range(j))*(H[n]-H[n-j])*
                       sum(row[3+r]*(n-j)**r for r in range(3))
                       for j,row in enumerate(blocks) if j<=n)
        a=newton([adjust(n) for n in range(D+1)])
        for i in range(D+1):
            blocks[i//3][i%3]+=sum(y*comb(i//3,k) for k,y in enumerate(a))
            b=[F(0)]*(len(a)-1)
            for k in range(len(a)-1,0,-1):
                b[k-1]=(a[k]-(k-i//3)*(b[k] if k<len(b) else 0))/k
            a=b
        assert all((E*c).denominator==1 for row in blocks for c in row)
        for n in range(6*m):
            assert sum(prod((n-i)**3 for i in range(j))*
                       sum((row[r]+H[n-j]*row[3+r])*(n-j)**r for r in range(3))
                       for j,row in enumerate(blocks) if j<=n)==0
        rows.append([int(sum(E*row[k]*x**(3*j) for j,row in enumerate(blocks)))
                     for k in range(6)])
    assert Matrix(rows).det()!=0
    A,B=[sum(t[n]*F(x**(3*n),fac(n)**3) for n in range(N+1))
         for t in [[1]*(N+1),H]]
    a,b=(B/A).as_integer_ratio()
    determinants=[abs(int(Matrix(rows[:i]+rows[i+1:]+[[-a,0,0,b,0,0]]).det()))
                  for i in range(6)]
    common=gcd(*determinants)
    assert common
    for p,r in factorint(x).items():
        v=18*m*r
        z=N
        while z>=p:
            z//=p
            v-=3*z+1
        assert common%p**max(0,v)==0
    print(x,m,b.bit_length(),flush=True)


if __name__=='__main__':
    for x in range(2,13):
        tests(x)
