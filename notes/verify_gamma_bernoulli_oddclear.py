from math import comb,lcm,isqrt
from flint import fmpq as Q
from sympy import primerange


def check(m):
    K=2*m+2
    H=[Q(0)]
    for i in range(1,43*m+1):
        H.append(H[-1]+Q(1,i))
    def A(a):
        return sum((-1)**(m-i)*comb(a+2*i+m,i)*comb(a+i-1,m-i)
                 *(H[a+2*i]-Q(1,2*(a+2*i))) for i in range(m+1))
    def I(a):
        return sum(Q(comb(K,j),a+j) for j in range(K+1))
    D=1
    for a in range(2*m+1,40*m,2):
        z=I(a)
        assert 2*(A(a+2)-A(a))==z
        assert 2*A(a)==4**m*H[m]+sum(comb(K-1,j)*H[a+j-1] for j in range(K))
        assert (a+K+1)*(a+K+2)*I(a+2)-a*(a+1)*z==K*2**(K+1)
        assert (a*comb(a+K,K)*z).q==1
        D=lcm(D,int(z.q))
    assert all(D%p==0 for p in primerange(isqrt(43*m)+1,3*m+4))
    print(m,D.bit_length())


if __name__=='__main__':
    for m in [8,12,16,20,32,40]:
        check(m)
