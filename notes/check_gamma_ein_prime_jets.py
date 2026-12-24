"""Check Hasse translations, including orders above the prime."""
from math import factorial,comb
from flint import fmpq_poly as Poly, fmpq as Q


def ein(d,n):
    coeff=[Q(0)]*(n+1)
    for i in range(1,n//d+1):
        coeff[d*i]=Q((-1)**(i-1),i*factorial(i))
    return Poly(coeff)


def check(d,p):
    s=p+2
    n=d*p*s+p
    f=ein(d,n)
    g=ein(d+1,n)
    h=ein(d+2,n)
    a=2+3*f-g
    b=1+2*f+g+h
    def power(a,k):
        v=[Poly([1])]
        for _ in range(k):
            v.append((v[-1]*a).truncate(n))
        return v
    A,B=power(a,s-2),power(b,2)
    full=(A[-1]*B[-1]).truncate(n)
    for l in range(s+1):
        small=Poly([])
        for i in range(max(0,l-2),min(l,s-2)+1):
            v=comb(s-2,i)*comb(2,l-i)*3**i*2**(l-i)
            small+=v*(A[s-2-i].truncate(p)*B[2-l+i].truncate(p))
        for j in range(p):
            diff=full[d*p*l+j]*p**(2*l)-(-1)**l*small[j]
            assert diff.q%p and diff.p%p==0,(d,p,l,j)
    return p*(s+1)


if __name__=='__main__':
    print(sum(check(d,p) for d in [1,3,24] for p in [5,7,11]),'checks passed')
