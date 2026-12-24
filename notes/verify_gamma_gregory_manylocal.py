from math import comb, factorial
from flint import fmpz_poly, fmpq_poly, fmpq
from sympy import primerange

def val(n,l):
    assert n
    a=0
    while n%l==0:
        n//=l
        a+=1
    return a

def test(N):
    P=fmpz_poly([1])
    for i in range(1,N+1):
        P*=fmpz_poly([i,-1])
    den=factorial(N)
    F=fmpq_poly([0]+[-fmpq(P[i],i*den) for i in range(1,N+1)])
    def diff(b,h,m):
        return sum((-1)**(m-i)*comb(m,i)*(F((b+1)*(1+h*i))-F(b*(1+h*i))) for i in range(m+1))
    J=N-2
    for l in (3,5):
        for t in (3,5):
            s=diff(15,15//t,t-1)
            v=val(s.p,l)-val(s.q,l)
            if l==t:
                assert v==1-J//(l-1)-val(J,l)
            else:
                assert v>=-N//(l*(l-1))-val(factorial(N),l).bit_length()
            print(N,l,t,v)
    count=edge=0
    for r in primerange(11,N//3+1):
        k=N//r
        if k>=r-1 or N%r==r-1 or (2**k-1)%r==0:
            continue
        s=diff(1,1,k)*r**(k+1)*k
        assert s.q%r and (s.p+(2**k-1)*s.q)%r==0
        count+=1
        edge+=N>=(k+1)*(r-1)
    print('bands, edges',count,edge)

for n in (362,542,902):
    test(n)
