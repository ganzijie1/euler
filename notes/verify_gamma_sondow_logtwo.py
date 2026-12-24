"""Check the log coefficient, diagonal and integral bounds exactly or by balls."""
from fractions import Fraction as Q
from math import comb,lcm
from flint import arb,ctx,fmpz_poly


def run(N,q):
    m=N//5
    k,h=m,m//10
    E=4*N**3
    v=fmpz_poly([0,1])
    t=1-v
    Z=sum(comb(m+j-1,j)*(v**j-t**m*(1-t**2)**j) for j in range(h))
    assert all(Z[j]==0 for j in range(h))
    W=-q*v**m*Z(1-v)
    P=sum(comb(m+j-1,j)*v**m*(1-v)**j for j in range(h))
    assert W==q*(P(v**2)-P) and P(1)==1
    C=[Q(1)]
    for j in range(1,k):
        C.append(-sum(C[j-r]/(r+1) for r in range(1,j+1)))
    C.append(Q(-1 if q>0 else 1))
    T=[Q(0)]*(Z.degree()+k+1)
    for j in range(h,Z.degree()+1):
        for r,y in enumerate(C):
            T[j+r]-=int(Z[j])*q*y
    T[h]+=E
    rat=-sum(Q(round(T[j]),j*comb(m+j-1,j)) for j in range(h,len(T)))
    assert lcm(*range(1,N+1))%rat.denominator==0
    ctx.prec=N+128
    value=q*arb(2).log()-arb(rat.numerator)/rat.denominator
    upper=Q(2*abs(q)*comb(m+h-1,h-1),k*comb(m+k-1,k))+Q(2*E,h*comb(m+h-1,h))
    assert value>0 and value<arb(upper.numerator)/upper.denominator
    print(N,q,value.str(8),float(upper),rat.denominator.bit_length())


if __name__=='__main__':
    for N in [200,400,800,1600]:
        for sign in [-1,1]:
            run(N,sign*2**(N//8))
