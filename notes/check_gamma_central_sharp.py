from math import prod,lcm
from check_gamma_central_height import check,E,P,Q


def reduced(r,M,primes):
    k=2*r+2
    U=E-1
    L=lcm(*range(1,k+1))
    mod={p:p**((k-1)//(p-1)) for p in primes}
    total=prod(mod.values())
    log=P([0]+[(-1)**(i-1)*(L//i) for i in range(1,k)])
    metrics=[]
    def edge(h,p,c):
        a=total//mod[p]
        b=a*pow(a,-1,mod[p])
        F=b*(E**((c-h)%p)-E**((-h)%p))
        coeff=F(E+1)
        G=P()
        for j in range(k-1):
            z=coeff[j+1]/L
            G+=P([z]).left_shift(j)
            coeff-=log.left_shift(j)*z
        assert not coeff.truncate(k)
        H=coeff.right_shift(k)(U)
        G=G(U)
        def rnd(f):
            return P([(a+Q(1,2)).floor() for a in f.coeffs()])
        R=F-log(U)*rnd(G)-U**k*rnd(H)
        assert R(1)==0 and R.denom()==1 and R.degree()<=2*k
        metrics.append((int(b).bit_length(),max((int(x).bit_length() for x in R.coeffs()),default=0)))
        return R.left_shift(h)
    check(r,M,primes,edge)
    print('edge count',len(metrics),'max bits before and after',max(a for a,b in metrics),max(b for a,b in metrics))


if __name__=='__main__':
    for r in (8,16,24,32):
        reduced(r,2048,[3,5,7,11,13,17,19,23,29,31])
