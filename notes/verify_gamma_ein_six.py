"""Recover the two exponential coefficient rows from six rational values."""
from math import factorial, gcd, lcm, comb
from fractions import Fraction
import sympy as s
from verify_gamma_ein_branch import values

n=s.Symbol('n')
A=s.diag(2,1,2,2,1,1,2)
A[3,2]=-s.Rational(1,2)
A[5,4]=s.Rational(1,2)
B=s.diag(0,0,0,s.Rational(1,2),0,s.Rational(1,2),0)
B[0,1]=1
B[0,2]=-1
B[1,4]=-2
B[2,3]=-s.Rational(1,2)
B[2,4]=2
B[2,6]=-2
B[3,5]=-2
B[4,5]=s.Rational(1,2)

def matrix():
    Y=s.eye(7)
    R=[]
    for j in range(6):
        R.append(Y[0,:])
        Y=(A.inv()*((n-j)*s.eye(7)-B)*Y).expand()
    return s.Matrix.vstack(*R,s.eye(7)[6,:])

if __name__=='__main__':
    R=matrix()
    print(s.factor(R.det(method='domain-ge')))
    print('det at 10',R.subs(n,10).det())
    for r in [Fraction(0),Fraction(1,2),Fraction(7,13)]:
        v=values(100,r)
        ratios=[]
        for j in range(6,101):
            mat=R.subs(n,j)
            rhs=s.Matrix([s.Rational(v[t])*2**t/factorial(t) for t in range(j,j-6,-1)]+[s.Rational(2**j,factorial(j))])
            rows=mat.inv()*rhs
            for t in [j,j-1]:
                F=sum(comb(2*t,2*i)*factorial(2*i)//factorial(i) for i in range(t+1))
                assert rows[4]*factorial(2*t)==F,(j,t,r)
                rows=A.inv()*(t*s.eye(7)-B)*rows
            d=lcm(*(z.denominator for z in v[j-5:j+1]))
            f=2**j*factorial(2*j)//factorial(j)
            ratios.append(f//gcd(f,d))
        print(r,'largest missing factor',max(ratios))
