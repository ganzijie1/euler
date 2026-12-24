from math import gcd,comb
from flint import fmpz_poly as Poly


def check(k,powers):
    z=Poly([0,1])
    for p,j in powers.items():
        P=(1-z)**k
        for q,d in powers.items():
            if q!=p:
                P*=1-z**(q**d)
        a=[0]*(p**j)
        for i,c in enumerate(P):
            for r in range(1,j+1):
                b=p**r
                for u in range((-2*i)%b,len(a),b):
                    a[u]+=int(c)
        g=gcd(*a)
        assert g and p**((k+len(powers)-1)//((p-1)*p**(j-1)))%g==0
        assert g==p**max(0,(k+len(powers)-1-p**(j-1))//((p-1)*p**(j-1)))
    return len(powers)


if __name__=='__main__':
    print(sum(check(k,{3:3,5:2,7:2,13:1,19:1}) for k in range(1,101)))
