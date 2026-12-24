from flint import fmpz_poly,fmpq as Q
from math import isqrt,factorial
from sympy import primerange


def test(b):
    n=2**b
    P=fmpz_poly([1])
    for j in range(n):
        P*=fmpz_poly([j*j,1])
    T,r=divmod(P,fmpz_poly([n*n,1]))
    M=[(-1)**i*Q.bernoulli(2*i+2)/(2*i+2)*(1+b*(4**(i+1)-1)) for i in range(n)]
    v=sum(t*x for t,x in zip(T,M))
    count=0
    for q in primerange(isqrt(2*n)+2,2*n):
        m=(q-1)//2
        k,r=divmod(n,q)
        j=2*k+int(r>m)
        if n-j*m>=m:
            continue
        B=pow(-r*r,k,q)
        for l in range(m+1 if r>m else 0,r):
            B=B*(l*l-r*r)%q
        if r>m:
            B=B*(-r*r)%q
        assert B
        assert int(v.q)%q==0 and int(v.q)%(q*q)
        assert (q*v).q%q
        mod=int((q*v).p)*pow(int((q*v).q),-1,q)%q
        expected=sum(int(T[l*m-1])*(-1)**(l*m+1)*pow(l,-1,q) for l in range(1,j+1))%q
        assert mod==expected and mod, (n,q,mod,expected)
        assert (mod*j-(-1)**(m*j+j)*B)%q==0,(n,q,m,j,B,mod)
        count+=1
    print(n,count)


if __name__=='__main__':
    for b in range(3,11):
        test(b)
