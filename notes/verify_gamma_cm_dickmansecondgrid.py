from fractions import Fraction as Q
from math import comb,lcm,gcd
count=0
for J in range(0,31):
    n=6*J+12
    D=lcm(*range(1,n+2))
    den=1
    for N in range(2*J+3,n+1):
        for j in range(J+1,N-J-1):
            a=-Q(1,(N-j)*comb(N,j))
            b=-Q(1,(N-j-1)*comb(N,j+1))
            assert (j+1)*a==(N-j-1)*b
            c=Q(j+1,(N+1)*comb(N,j))-Q(N-j-1,(N+1)*comb(N,j+1))
            assert c==Q(1,(N+1)*comb(N,j+1))
            if j<N-J-2:
                assert (j+2)*c==Q(N-j-1,(N+1)*comb(N,j+2))
            den=lcm(den,c.denominator)
            count+=1
    assert den==D
print('adjacent second integral checks',count)
