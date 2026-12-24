from flint import fmpq as Q, fmpq_mat
from math import comb
from sympy import primerange


def val(z,p):
    if not z:
        raise ValueError()
    n = 0
    while z%p == 0:
        n += 1
        z //= p
    return n


def v(x,p):
    return val(x.numerator,p)-val(x.denominator,p)


def check(limit=48):
    u=[(-1)**i*Q.bernoulli(2*i+2)/(2*i+2) for i in range(2*limit)]
    det=[Q(1)]
    count=0
    extra=[]
    for r in range(1,limit+1):
        D = fmpq_mat([u[j:j+r] for j in range(r)]).det()
        det.append(D)
        assert v(D,2)==-2*r-2*sum(val(comb(2*i,i),2) for i in range(r))
        for p in primerange(3,4*r+3):
            d=(p-1)//2
            L,a=divmod(r,d)
            b=min(a,d-a)
            e=d*sum(1+val(2*j+1,p)+2*val(comb(2*j,j),p) for j in range(L))
            e+=max(0,2*a-d)*(1+val(2*L+1,p))+2*a*val(comb(2*L,L),p)
            k=v(D,p)+e
            assert k>=0 and (k==0)==(v(det[b],p)==0)
            if k>0:
                extra.append((r,p,b,k))
            count+=1
    print(count,"odd cases. Extra valuations:",len(extra),extra[:8])

if __name__=='__main__':
    check()
