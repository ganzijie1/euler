"""Laurent trace coefficients, gcd chain and exact integer projection."""
from flint import fmpz_poly,fmpz
from math import log



def data(p,linear=False):
    x=fmpz_poly([0,1])
    r=fmpz_poly([1])
    f=[fmpz(1)]
    for j in range(1,p):
        r*=x+j
        f.append(j*f[-1])
    c=[fmpz(0)]*p
    for j in range(2,p):
        v=0
        if j%2==0:
            v-=6*(-1)**(j//2)*(f[j]//f[j//2])
        if j%3==0:
            v+=6*(-1)**(j//3)*(f[j]//f[j//3])
        c[j]=r[j]*((j+1)*v//j)
        assert c[j]%p==0
    if linear:
        c=[fmpz(0)]*p
        for j in range(2,p):
            for d,m in [(2,2),(3,-2)]:
                if j%d==0:
                    k=j//d
                    z=r[j]*(1+j)*(-1)**(k-1)*(f[j]//(k*f[k]))
                    assert z%p==0
                    c[k]+=m*z
                    if d==2:
                        c[0]+=z
    # Evaluate at z + 3 + z^(-1), storing centered coefficients.
    a=fmpz_poly()
    for j in range(p-1,-1,-1):
        a*=fmpz_poly([1,3,1])
        a[p-1-j]+=c[j]
    a=[a[p-1+j] for j in range(p)]
    g=[fmpz(0)]*(p+1)
    g[-1]=f[-1]
    for j in range(p-1,0,-1):
        g[j]=g[j+1].gcd(a[j])
        assert g[j]==g[j+1].gcd(c[j])
    assert (a[0]-c[0])%g[1]==0
    return a,g,f[-1]


if __name__=="__main__":
    for p in [101,211,401,809,1201]:
        a,g,d=data(p,True)
        losses=[(log(abs(int(a[j])))-log(int(d))+log(int(g[j+1]//g[j])),j) for j in range(1,p) if a[j] and g[j+1]>g[j]]
        print(p,round(log(abs(int(a[0])))-log(int(d)),5),
              [(round(t,3),j) for t,j in sorted(losses,reverse=True)[:5]])
