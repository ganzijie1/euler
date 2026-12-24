"""Recover J/H by six adjacent ratios and a seven-row solve."""
from verify_gamma_ein_six import A,B,n,s,matrix
from verify_gamma_ein_branch import values
from fractions import Fraction
from math import factorial,comb,log

def check(r,N):
    a=values(N,r)
    R=matrix()[:6,:]
    R=R.col_join((R[-1,:].subs(n,n-1)*A.inv()*(n*s.eye(7)-B)).expand())
    count=0
    sizes=[]
    for m in range(12,N+1):
        ratios=[a[j-1]/a[j] for j in range(m,m-6,-1)]
        sizes.append(log(ratios[0].denominator)/(m*log(m)))
        v=[s.Integer(1)]
        for j,t in enumerate(ratios):
            v.append(v[-1]*s.Rational(t)*s.Rational(m-j,2))
        u=R.subs(n,m).inv()*s.Matrix(v)
        c=lambda j:sum(comb(2*j,2*i)*factorial(2*i)//factorial(i) for i in range(j+1))
        assert u[5]/u[4]==2*m-s.Rational(4*m*(2*m-1)*c(m-1),c(m))
        count+=1
    print(r, count, 'recoveries verified, final relative log denominator',round(sizes[-1],4))

if __name__=='__main__':
    for x in (Fraction(0),Fraction(1,2),Fraction(7,13)):
        check(x,120)
