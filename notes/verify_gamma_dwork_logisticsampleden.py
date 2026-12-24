from math import factorial,lcm,log
from flint import fmpq as Q,fmpz_poly
from sympy import primerange

def vp(a,p):
    n=0
    while a%p==0:
        a//=p
        n+=1
    return n

def test(n):
    moments=[Q.bernoulli(2*j)*(2-4**j)*(-1)**j for j in range(n+1)]
    f=fmpz_poly([1])
    h=1
    v=[Q(1)]
    for k in range(1,n+1):
        f*=fmpz_poly([-(k-1)**2,1])
        a=sum(moments[j]*int(f[j]) for j in range(k+1))
        v.append(a)
        h=lcm(h,int((2*a/factorial(2*k)).q))
    for p in primerange(3,2*n+2):
        if p%4==1:
            assert p**vp(h,p)<=2*n+1
        elif p<=n:
            q=n//p-1
            t=(p-1)//2
            r=(-q)%t if q else t
            k=q*p+r
            assert v[k] and vp(int(v[k].q),p)==1
            assert vp(h,p)>=1+vp(factorial(2*k),p)
    print(n,len(str(h)),log(h)/(n*log(n)),flush=True)

if __name__=='__main__':
    for n in (10,25,50,100,200,400):
        test(n)
