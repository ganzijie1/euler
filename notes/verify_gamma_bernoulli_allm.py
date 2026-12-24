from verify_gamma_bernoulli_inverse import inverse,Q,vp
from sympy import primerange
from math import factorial,comb


def test(m,a,h):
    from flint import fmpz_poly as Poly
    y=Poly([0,1])
    u,v=Poly([]),y
    for i in range(1,h):
        u,v=v,(y+2)*v-u+2*y
    W=v//y
    n=2*m
    t=h*h*(sum(Q(1,j) for j in range(1,n+1))-Q(1,2*n))
    U=Q(1,n*n-1)
    for j in range(1,m+1):
        b=sum(W[i]*(-1)**(j-i)*a[j-i] for i in range(min(j,h-1)+1))
        t-=b*U
        U*=Q(2*j*(2*j+1),n*n-(j+1)**2)
    cnt=0
    for p in primerange(3,m):
        k,r=divmod(m,p)
        if not (h<=r and 3*r+h<p and k+r<(p-1)//2 and 3*m+h<p*p):
            continue
        w=sum((h-abs(j))*(n+j)**(2*k) for j in range(1-h,h))
        c=-w*factorial(k)*pow(2*k*factorial(3*k),-1,p)%p
        x=t*p**(2*k+1)
        assert int(x.p)*pow(int(x.q),-1,p)%p==c,(m,h,p,c)
        cnt+=1
    return cnt


if __name__=='__main__':
    a=inverse(320)
    print(sum(test(m,a,h) for m in range(40,321,8) for h in range(1,5)))
