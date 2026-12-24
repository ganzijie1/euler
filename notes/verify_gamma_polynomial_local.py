from flint import fmpz_poly as Poly
from math import prod
from sympy import primerange

X=Poly([0,1])
count=0
for d in range(2,7):
    U=prod(X**k-1 for k in range(1,d+2))
    R=U.degree()
    for p in primerange(5,14):
        S=p
        while S<R:
            S*=p
        P=S*S
        V=prod(Poly.cyclotomic(n) for n in range(1,R+1) if n%p)
        # Form V(X^S)^S as a sparse expansion.
        power=V**S
        coeff=[0]*(power.degree()*S+1)
        coeff[::S]=power.coeffs()
        A=Poly(coeff)
        Q,rem=divmod(A,U)
        assert not rem
        reduced=Poly([int(c+P//2)%P-P//2 for c in Q.coeffs()])
        C=U*reduced
        assert not C%((X-1)**(d+1))
        assert all(i*int(c)%P==0 for i,c in enumerate(C.coeffs()))
        total=sum((i//P)*int(C[i]) for i in range(P,C.degree()+1,P))
        assert total%p==int(V.derivative()(1))%p!=0
        assert sum(abs(int(c)) for c in C.coeffs()) <= (P//2)*(Q.degree()+1)*sum(abs(int(c)) for c in U.coeffs())
        count+=1
print(count,'rounding and local unit checks')
