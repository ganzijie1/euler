"""Integer lifting at prime powers and verification of the fiber identities."""
from math import comb
from flint import fmpz_poly
from sympy import primerange


def check(m,h):
    v=fmpz_poly([0,1])
    t=1-v
    Z=sum(comb(m+j-1,j)*(v**j-t**m*(1-t**2)**j) for j in range(h))
    count=0
    for p in primerange(2,h//2+1):
        a,d=1,p
        while 2*a*d<=h:
            f=1-t**d
            delta=(-1)**(d+1)
            L=(f-delta*v**d)//p
            assert f==delta*v**d+p*L
            pref=delta**a*(Z//(v**(a*d)))
            Q=pref*sum(comb(a,i)*f**(i-1)*(-p*L)**(a-i) for i in range(1,a+1))
            S=pref*(-L)**a
            assert Z==f*Q+d*S
            assert Q.degree()<=Z.degree()-d and S.degree()<=Z.degree()
            assert all(not Q[j] and not S[j] for j in range(h-a*d))
            # d times the coefficients of the primitive in u=1-x
            J=[fmpz_poly()]+[Q*v*comb(d,j)*(-1)**j for j in range(1,d+1)]
            J[1]+=Q*f
            assert not sum(x*v**j for j,x in enumerate(J))
            J.append(fmpz_poly())
            for j in range(d+1):
                H=v*Q*comb(d,j)*(-1)**j+S*(int(j==0)-int(j==1))
                assert d*H==Z*(int(j==0)-int(j==1))+j*J[j]-(j+1)*J[j+1]
            a+=1
            d*=p
            count+=1
    print(m,h,count)


if __name__=='__main__':
    for h in [10,20,50,100]:
        check(h*10,h)
