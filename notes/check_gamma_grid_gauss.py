"""Independent modular evaluation using Morita factorials on positive residues."""
from math import prod


def check(p,f):
    T=p**f
    modulus=T*T
    def unit_product(n):
        u=1
        for k in range(1,n+1):
            if k%p:
                u=u*k%modulus
        return u
    def log(u):
        y=pow(u,p-1,modulus)-1
        total=0
        for i in range(1,4*f+1):
            t=i
            while t%p==0:
                t//=p
            total+=(-1)**(i+1)*(y**i//(i//t))*pow(t,-1,modulus)
        return total*pow(p-1,-1,modulus)%modulus
    cycle=prod(unit_product((p**i*pow(T-1,-1,modulus))%modulus-1)
               for i in range(f))%modulus
    tail=prod(unit_product(p**i) for i in range(2*f))%modulus
    slope=-sum(p**i*sum(pow(k,-1,T) for k in range(1,p**i+1) if k%p)
               for i in range(f))%T
    residual=log(cycle*tail%modulus)
    assert residual==T*slope and slope%p==p-1
    print(p,f,slope,flush=True)


if __name__=='__main__':
    for p,limit in ((3,6),(5,4),(7,3)):
        for f in range(2,limit+1):
            check(p,f)
