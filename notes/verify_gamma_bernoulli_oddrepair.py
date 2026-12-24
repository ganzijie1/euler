from math import gcd,lcm,comb,prod,factorial,isqrt
from fractions import Fraction


def run(N):
    A=N//7+1
    A += (1-A)%2
    B=N//3
    k=isqrt(N)
    D=k+5
    J=lcm(*range(1,N+1))
    g=0
    for r,c in enumerate((-1,1,1,-2,1,1,-1)):
        d=c*prod(j-r for j in range(7) if j!=r)
        def z(a,h):
            return Fraction(d*(-6*h)**D*factorial(D),
                            prod(3*a+r+6*h*j for j in range(D+1)))
        for a in range(A,B-1-2*D,2):
            f=z(a,1)*J
            assert f.denominator==1
            g=gcd(g,f.numerator)
        for h in (1,(B-2-A)//(2*D)):
            def diff(n):
                return sum(Fraction(1,j) for j in range(n+1,n+3))+Fraction(1,2*n)-Fraction(1,2*n+4)
            val=0
            for j in range(D+1):
                n=A+2*h*j
                diff3=sum(Fraction(1,l) for l in range(3*n+1,3*n+7))+Fraction(1,6*n)-Fraction(1,6*n+12)
                val+=(-1)**(D-j)*comb(D,j)*prod(3*n+s for s in range(7) if s!=r)*(diff3-diff(n))
            assert val==z(A,h)
    allg=g
    for p in (2,3,5):
        P=p
        while p*P<=N:
            P*=p
        x=P
        while 2*x<=N:
            x*=2
        last=(x+2)//3
        if last%2==0:
            last+=1
        if last-2*k<A:
            continue
        def F(n):
            return sum(J//j for j in range(1,n+1))-J//(2*n) if n%2==0 else sum(J//j for j in range(1,n+1))-(J//n)//2
        num=sum((-1)**i*comb(k,i)*(F(3*(last-2*i))-F(last-2*i)) for i in range(k+1))
        allg=gcd(allg,num)
        if P>18*k+18:
            assert num%p
    print(N,k,g,allg)
    if N-3*A >= 12*D+12:
        assert 720%g==0


if __name__=='__main__':
    for n in (303,405,501,603,915,1203,1803,2403,3603):
        run(n)
