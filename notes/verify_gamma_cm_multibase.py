from verify_gamma_cm_pair import Q, Poly, arb, ctx, h, pair
from math import gcd, lcm, log
from sympy import primerange

def bezout(a,b):
    x,y=1,0
    while b:
        x,y=y,x-a//b*y
        a,b=b,a%b
    return a,x

def multi(n,m,S):
    ell=n.bit_length()-1
    assert n==2**ell and S[0]==2 and m<=n
    x=[Q(n*n,j*j) for j in range(n,n+m+1)]
    p=Poly([1])
    for y in x:
        p*=Poly([-y,1])
    basis=[]
    for y in x:
        f=p//Poly([-y,1])
        basis.append(f/f(y))
    C=[sum((f*(h(j)-h(q*j)) for j,f in enumerate(basis,n)),Poly([])) for q in S]
    val=h(n)+ell*C[0][0]
    den=1
    for r in range(1,m+1):
        b=[q**(2*r)-1 for q in S]
        g=gcd(*b)
        den=lcm(den,g)
        B=[v//g for v in b]
        d=B[0]
        z=[-1]
        for a in B[1:]:
            e,u=bezout(d,a)
            z=[i*u for i in z]+[-(e-d*u)//a]
            d=e
        assert d==1 and sum(i*j for i,j in zip(z,B))==-1
        coeff=[Q(a+1,g)*f[r] for a,f in zip(b,C)]
        for j in range(1,len(S)):
            z[j]%=B[0]
            if z[j] and coeff[j]*B[0]>coeff[0]*B[j]:
                z[j]-=B[0]
        z[0]=(-1-sum(i*j for i,j in zip(z[1:],B[1:])))//B[0]
        assert sum(i*j for i,j in zip(z,B))==-1
        piece=sum(c*i for c,i in zip(coeff,z))
        assert piece<=-coeff[0]/B[0]
        val+=piece
    return val,den

if __name__=='__main__':
    ctx.prec=3000
    for n in [8,16,32,64,128,256]:
        m=n//4
        a,w=pair(n,m)
        for k in [2,3,4]:
            S=list(primerange(2,10))[:k]
            y,d=multi(n,m,S)
            assert y<=a and arb.const_euler()>arb(y)
            print(n,m,k,round(-float((arb.const_euler()-arb(y)).log()),2),round(log(d),2),round(log(int(y.q)),2))
