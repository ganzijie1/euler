from math import factorial,lcm,log
from fractions import Fraction as Q
from sympy import primerange
def v(a,p):
    assert a
    u=0
    while a%p==0:
        u+=1
        a//=p
    return u
def check(B):
    E=[1]
    s=[]
    checks=0
    for n in range(1,B+1):
        s.append(Q(0))
        s=[x+Q(y,n*(n+1)) for x,y in zip(s,E)]
        for p in primerange(3,n):
            if n%p:
                k=n//p
                assert v(s[k].denominator,p)-v(s[k].numerator,p)==2*v(factorial(n),p)+v(n+1,p)
                checks+=1
        if n in (10,25,50,100,200,400):
            D=lcm(*[(t*Q(factorial(2*k+2)*(2**(2*k+3)-1),4**(k+1))).denominator for k,t in enumerate(s)])
            print(n,len(str(D)),log(D)/(n*log(n)))
        E=[x+y*Q(1,n*n) for x,y in zip(E+[0],[0]+E)]
    print(checks)
if __name__=='__main__':
    check(200)
