from math import comb, factorial, gcd, lcm
from fractions import Fraction as R

def check(K):
    H=[R(0)]
    Q=[1,0]
    for j in range(1,K+1):
        H.append(H[-1]+R(1,j))
        Q.append(-2*j*Q[-1]-j*j*Q[-2])
    count=0
    for n in range(2,K+1):
        q=[factorial(j)*comb(n,j)**2 for j in range(n+1)]
        old=None
        for m in range(1,n+1):
            d=n-m
            diag=2*H[m]+sum((-1)**j*factorial(j-1)*comb(m,j)**2 for j in range(1,m+1))
            cut=diag+sum(R((-1)**(m+j+1)*Q[j],(j-m)*factorial(j-m)*comb(j,m)**2) for j in range(m+1,n+1))
            val=sum(R((-1)**(j-d+2*n)*q[j],(j-d)*q[d]) for j in range(n+1) if j!=d)
            assert cut==2*H[m]-H[d]+val
            assert val.denominator//gcd(val.denominator,cut.denominator)<=lcm(*range(1,n+1))
            if old is not None:
                assert cut-old==R((-1)**(m+n+1)*factorial(m-1)**2*factorial(n-m)*(Q[n+1]+(n+1-m)*Q[n]),factorial(n)**2)
            old=cut
            count+=1
    return count
if __name__=='__main__':
    print(check(60))
