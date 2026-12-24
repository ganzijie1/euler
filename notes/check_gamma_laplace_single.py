"""Check the index by Hermite normal form in divided-power coordinates."""
from math import factorial, comb, prod
from sympy import Matrix, primerange
from sympy.matrices.normalforms import hermite_normal_form

def test(m,a):
    M=Matrix([[factorial(j)*comb(n,j)*(a*i)**(n-j) if j<=n else 0
               for i in range(m+1) for j in range(m+1-i)]
              for n in range(m+1)])
    det=abs(hermite_normal_form(M,D=prod(factorial(n) for n in range(m+1))).det())
    value=prod(p**(n//p) for p in primerange(2,m+1) if a%p for n in range(m+1))
    assert det*value==prod(factorial(n) for n in range(m+1))
    return value

if __name__=="__main__":
    for a in (1,2,3,6,-5):
        for m in range(1,17):
            test(m,a)
    print("80 lattice indices checked")

