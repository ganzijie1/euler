from verify_gamma_cm_multibase import bezout, pair, h, Poly, Q, ctx, arb, log, gcd, lcm

def directed(b,coeff):
    d=b[0]
    z=[-1]
    for a in b[1:]:
        e,u=bezout(d,a)
        z=[i*u for i in z]+[-(e-d*u)//a]
        d=e
    assert d==1
    R=0
    for j in reversed(range(1,len(b))):
        step=b[0]
        z[j]+=step*((-R-b[j]*z[j])//(b[j]*step))
        if coeff[j]*b[j-1]<coeff[j-1]*b[j]:
            z[j]+=step
        R+=z[j]*b[j]
        assert abs(R)<=step*b[j]
    z[0]=(-1-R)//b[0]
    assert sum(i*j for i,j in zip(z,b))==-1
    v=sum(c*i for c,i in zip(coeff,z))
    assert v<=-coeff[0]/b[0]
    return z,v

def calc(n,m,B):
    ell=n.bit_length()-1
    x=[Q(n*n,j*j) for j in range(n,n+m+1)]
    p=Poly([1])
    for y in x:
        p*=Poly([-y,1])
    basis=[]
    for y in x:
        f=p//Poly([-y,1])
        basis.append(f/f(y))
    C=[sum((f*(h(j)-h(q*j)) for j,f in enumerate(basis,n)),Poly([])) for q in range(2,B+1)]
    val=h(n)+ell*C[0][0]
    den=1
    for r in range(1,m+1):
        b=[q**(2*r)-1 for q in range(2,B+1)]
        g=gcd(*b)
        den=lcm(den,g)
        z,v=directed([t//g for t in b],[Q(t+1,g)*f[r] for t,f in zip(b,C)])
        assert max(map(abs,z))<=4*9**r
        val+=v
    return val,den

if __name__=='__main__':
    ctx.prec=3000
    for n in [8,16,32,64,128,256]:
        m=n//4
        a,w=pair(n,m)
        for B in [3,5,8]:
            y,d=calc(n,m,B)
            assert y<=a and arb.const_euler()>arb(y)
            print(n,m,B,round(-float((arb.const_euler()-arb(y)).log()),2),round(log(d),2),round(log(int(y.q)),2))
