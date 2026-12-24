from flint import fmpz_mat
from math import prod, factorial
from sympy import primerange

for n in range(2, 31):
    T = fmpz_mat([[2*i+1 if i == j else -max(i,j) if abs(i-j)==1 else 0
                   for j in range(n)] for i in range(n)])
    M = fmpz_mat([(T**i).entries() for i in range(n)])
    S = M.snf()
    assert (M*M.transpose()).det()*factorial(n) == prod(j**(2*j) for j in range(1,n+1))
    # The small prime portion of the following stronger formula is experimental.
    for i in range(n):
        d = prod(p**max(0,(i-n%p**k)//p**k)
                 for p in primerange(2,n+1) for k in range(1,n.bit_length()))
        assert S[i,i] == d, (n,i,d,S[i,i])
print("Verified n=2..30")
