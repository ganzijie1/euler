from flint import fmpz_poly, fmpz
from math import factorial


def vp(t,p):
    assert t
    r=0
    while t%p==0:
        t//=p
        r+=1
    return r


def check(N):
    t=fmpz_poly([0,1])
    A,B=fmpz_poly([1]),t
    moments=[2]+[fmpz(factorial(k-1)+2*factorial(2*k+1)-2*factorial(2*k-1)) for k in range(1,N+1)]
    bases=[]
    total=0
    for j in range(1,2*N):
        A,B=B,t*B-j*j*A
        if j%2==0:
            continue
        n=(j+1)//2
        if n<=6:
            bases.append(B)
        for p in (7,11,13,17,19,23,29,31,37,41,43):
            a,s=divmod(n,p)
            if not (8*s<p and 5*p<8*(a%p)<7*p and a>=2*p):
                continue
            rise=1
            z=0
            for k in range(s+1):
                z+=rise*(1 if not s else bases[s-1][2*k])
                rise*=a+k
            if z%p==0:
                continue
            val=sum(B[2*k]*moments[k] for k in range(n+1))
            d=factorial(a-1)
            assert val%p**(vp(d,p)+1)==(z*d)%p**(vp(d,p)+1)
            assert vp(B[0],p)-vp(val,p)>=a
            total+=1
    return total


if __name__=='__main__':
    print(check(720))
