from check_gamma_forward_integer import project
from check_gamma_forward_unit import P,Q,E,u
from math import lcm
from sympy import primerange

def verify(k,cut,a):
    C,B=project(k,cut,a)
    W=P([Q((-1)**i,i+1) for i in range(2*k)])
    X=sum((W.truncate(j)(u)*v for j,v in C.items()),P()).left_shift(a)
    a=next(i for i,c in enumerate(X.coeffs()) if c)
    L=lcm(*range(1,2*k+1))
    p=X.right_shift(a)*L
    r=P((p*p(-E)).coeffs()[::2])
    z=(p(E**2)*p(-E)*(1-E**2)).left_shift(a)-r*(1-E)
    assert z[0]==-p[0]**2 and z(1)==0 and z.denom()==1
    b=z+p[0]**2
    assert not b[0] and b(1)==p[0]**2
    for y in (L*X,L*X*b):
        n=y.degree()
        for q in primerange(2,n+1):
            v=0
            m=q
            while m<=n:
                v+=sum(y[i] for i in range(m,n+1,m))
                m*=q
            assert v==0
    print(k,'last shift',b.degree(),'denominator bits',int(p[0]**2).bit_length())

if __name__=='__main__':
    for params in [(31,5,3),(43,7,5),(59,11,7)]:
        verify(*params)

def rank_test():
    from sympy import factorint,primerange
    from flint import fmpz_mat
    for X in (E,2*E**2-E**4,(3*E**2-E**8)/2):
        T=X.degree()
        S=4*(T+1)**2
        primes=list(primerange(2,T+S+1))
        factors=[factorint(i) for i in range(1,T+S+1)]
        rows=[]
        for s in range(1,S+1):
            vals={}
            for j,c in enumerate(X.coeffs()):
                if c:
                    for p,v in factors[s+j-1].items():
                        vals[p]=vals.get(p,0)+int(2*c)*v
            rows.append([2]+[vals.get(p,0) for p in primes])
        rank=fmpz_mat(rows).rank()
        assert rank==1+len(primes)
        print('degree',T,'shifts',S,'joint rank',rank)

if __name__=='__main__':
    rank_test()
