"""Independent direct integer-system check of the first forbidden jet."""
from fractions import Fraction as Q
from math import gcd,lcm
from sympy import Matrix, factorint, nextprime
from sympy.matrices.normalforms import hermite_normal_form

def order_formula(b):
    p=2
    while b%p==0:
        p=int(nextprime(p))
    d=p
    for prime,e in factorint(b).items():
        M=prime**(e+1)
        extra=(M//2 if e%6==1 else M if e%6==4 else 0) if prime==2 else 0
        d=min(d,(e+1)*M+extra)
    return d

def local(a,b):
    p=2
    while b%p==0:
        p=int(nextprime(p))
    c=[Q(b,a)]
    for j in range(1,p):
        c.append(Q(b,a)*sum((-1)**(i-1)*c[j-i]/i for i in range(1,j+1)))
        if gcd(c[-1].denominator,b)>1:
            return j
    return p

def feasible(a,b,k):
    # C_i, B_i in the variable z-1. Remove the given constant terms.
    d=lcm(*range(1,k+1))
    M=Matrix(k,2*k,lambda i,j: (d*b*int(i==j) if j<k else
             -d*a if j-k==i else
             b*((-1)**(i-j+k-1))*(d//(i-j+k)) if j-k<i else 0))
    rhs=Matrix([-b*b*(-1)**i*(d//(i+1)) for i in range(k)])
    H=hermite_normal_form(M,D=(b*d)**k)
    return all(x.is_Integer for x in H.inv()*rhs)

if __name__=="__main__":
    count=0
    for b in list(range(1,101))+[210,2310,30030,510510,9699690,720720,12252240]:
        for a in (1,b+1,2*b-1):
            d=local(a,b)
            assert d==order_formula(b)
            assert feasible(a,b,d-1)
            assert not feasible(a,b,d)
            count+=1
        if b>100:
            print(b,d)
    print(count,"local orders verified")
