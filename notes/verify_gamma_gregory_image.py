from math import factorial,gcd,lcm
from flint import fmpz_poly
from sympy import primerange

def image(p):
    n=p-1
    F=fmpz_poly([1])
    for i in range(1,n+1):
        F*=fmpz_poly([i,-1])
    M=lcm(*range(1,n+1))
    D=M*factorial(n)
    P=fmpz_poly([0]+[-F[i]*(M//i) for i in range(1,n+1)])
    y=[int(P(i)) for i in range(n+1)]
    def diff(a,b):
        return y[a*b]-y[a]-y[b]+y[1]
    g=h=0
    for a in range(2,n+1):
        for b in range(2,n//a+1):
            z=diff(a,b)
            g=gcd(g,z)
            m=(a-1)*(b-1)
            u=m*((a+1)*(b+1)-9)//2
            assert u*2==m*((a+1)*(b+1)-9)
            h=gcd(h,z-m*diff(2,2)-u*(5*diff(2,3)-6*diff(2,2)-diff(3,3)))
    return g//gcd(g,D),h//gcd(h,D),h//g

if __name__=='__main__':
    for p in primerange(17,220):
        print(p,*image(p))
