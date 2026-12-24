from flint import fmpz_poly as Poly,fmpq as R,fmpz
from math import factorial


def v(x,prime):
    x=R(x)
    def order(i):
        j=0
        while i%prime==0:
            i//=prime
            j+=1
        return j
    assert x
    return order(x.p)-order(x.q)


def check(H,N,prime):
    x=Poly([0,1])
    m=[2]+[fmpz(factorial(k-1)+2*factorial(2*k+1)-2*factorial(2*k-1)) for k in range(1,N+1)]
    A,B=Poly([1]),x
    p=Poly([1])
    d=1
    units=[0]
    largest=-100
    for j in range(1,2*N):
        A,B=B,x*B-j*j*A
        if not j%2:
            continue
        n=(j+1)//2
        p*=x+4*H*H*(n-1)**2
        d*=(2*n-1)**2
        assert B[0]==(-1)**n*d
        u=R(sum(p[k]*m[k] for k in range(1,n+1)),factorial(n-1))
        if n>=prime:
            assert v(u,prime)==0
        elif v(u,prime):
            print('small index',prime,n,v(u,prime))
        units.append(u)
        raw=sum(B[2*k]*m[k]*H**(2*(n-k)) for k in range(1,n+1))
        s=R(raw,factorial(n))
        tail=R(0)
        fact=1
        for l in range(n):
            tail+=R(fact,factorial(l)*(n-l))*units[n-l]
            fact*=-H**2*(2*(n-l)-1)**2
        assert s==tail
        assert v(s,prime)>=-n.bit_length()
        largest=max(largest,v(s,prime))
    print(H,N,prime,largest)


if __name__=='__main__':
    for H in (2,4,6,10):
        check(H,100,2)
    for H in (3,5,7,9,15):
        check(H,100,3 if H%3==0 else H)
