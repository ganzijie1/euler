from flint import fmpq as R, fmpq_poly as Poly
from math import comb, factorial


def check(n):
    x=Poly([0,1])
    p=Poly([1])
    prev=Poly([])
    logseries=Poly([R(2,i) if i%2 else R(0) for i in range(2*n+1)])
    root=Poly([R(comb(i,i//2),2**i) if not i%2 else R(0) for i in range(2*n+1)])
    powers=[root*logseries**(2*j) for j in range(5)]
    for i in range(2*n+1):
        if i%2==0:
            for j,q in enumerate(powers):
                assert p[2*j]*factorial(2*j)==(-1)**(j+i//2)*q[i]
        p,prev=(2*x*p-i*prev)/R(i+1),p
    print(5*(n+1))


if __name__=='__main__':
    check(64)
