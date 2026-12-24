"""Check HP recurrence, translated harmonic terms, and quadratic integral lifts."""
from math import comb,factorial,gcd,lcm
from fractions import Fraction as F
from sympy import primerange

def check(limit):
    H=[F(0)]
    q=[1,2]
    p=[F(0),F(1)]
    k=[]
    J=1
    for i in range(1,limit+1):
        H.append(H[-1]+F(1,i))
    for n in range(2,limit+1):
        q.append(2*n*q[-1]-(n-1)**2*q[-2])
        p.append(2*n*p[-1]-(n-1)**2*p[-2]-F(n-2,n))
    for n in range(limit+1):
        z=2*H[n]*q[n]-p[n]
        assert z.denominator==1
        k.append(int(z))
        D=(2*H[n]).denominator
        assert p[n].denominator==D//gcd(D,q[n])
        assert (p[n]/q[n]).denominator%p[n].denominator==0
        for prime in primerange(2,n+1):
            a,s=divmod(n,prime)
            assert (q[n]-q[s])%prime==0
            assert (k[n]-k[s]+a*(a+2)*q[s])%prime==0
        if n>=2:
            J=n*n*J-(n-1)**2*q[n-2]
            assert J==(n*n*p[n-1]+1)*q[n]-n*n*q[n-1]*p[n]
        if 0<n<=80:
            w=[factorial(j)*comb(n,j)**2 for j in range(n+1)]
            def value(P):
                c,b,a=P
                A=B=0
                for j,t in enumerate(w):
                    v=c+j*(b+j*a)
                    der=b+2*j*a
                    A+=t*(der+v*(2*H[n-j]-H[j]))
                    B+=t*v
                return A,B
            assert value((1,0,0))==(p[n],q[n])
            assert value((0,1,0))==(n*n*p[n-1]+1,n*n*q[n-1])
            assert value((n*n,-2*n-1,1))==(-1,0)
            values=[1]*(n+1)
            ders=[0]*(n+1)
            moments=[]
            for h in range(2*n+2):
                moment=sum(w[j]*(ders[j]+(2*H[n-j]-H[j])*values[j]) for j in range(n+1))
                if h>=2:
                    i=h-2
                    assert moment==2*(n-i)*moments[-1]-(n-i)**2*moments[-2]-(-1)**i*factorial(i)
                moments.append(moment)
                ders=[(j-h)*v+values[j] for j,v in enumerate(ders)]
                values=[(j-h)*v for j,v in enumerate(values)]
            Q=n*n*q[n-1]
            u=pow(q[n],-1,Q)
            v=(1-q[n]*u)//Q
            L=lcm(*range(1,n+1))
            A,B=value((u,v,0))
            assert B==1
            for a,b in [(1,0),(0,1),(7,9)]:
                t=L**2*(b*A-a)
                R=(L**2*b*u+t*n*n,L**2*b*v-t*(2*n+1),t)
                assert all(x%L==0 for x in R)
                assert value(R)==(a*L**2,b*L**2)
    for n in range(1,min(200,limit-1)):
        a,b=0,1
        for m in range(n+1,min(n+40,limit+1)):
            assert b%gcd(q[n],q[m])==0
            assert 0<b<=(2*m)**(m-n)
            a,b=b,2*(m+1)*b-m*m*a
    print("Verified through",limit,"joint prime factors",[(n,gcd(q[n],k[n])) for n in range(1,limit+1) if gcd(q[n],k[n])>1])

if __name__=="__main__":
    check(1000)
