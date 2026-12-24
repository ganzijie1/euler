from flint import fmpq as Q, arb, ctx
from math import comb, prod


def v(z,p):
    def iv(x):
        assert x
        t=0
        while x%p==0:
            t+=1
            x//=p
        return t
    return iv(z.p)-iv(z.q)


def test(p,N):
    h=[Q(0)]
    for i in range(1,N+2*p):
        h.append(h[-1]+Q(1,i))
    R,B=[],[]
    for i in range(N+2*p):
        a=1
        x=1
        b=h[i]
        for j in range(i//p):
            a=a*prod(range(i-p*j-p+1,i-p*j+1))//(p*(j+1))
            x+=a*a
            b+=a*a*(h[i-p*(j+1)]-h[j+1]/p)
        R.append(x)
        B.append(-2*p*b/(p-1))
    prev=None
    for n in [10,20,40,80,160,N]:
        q=sum(p**i*R[n+i]**(2*p) for i in range(2*p))
        b=sum(p**i*R[n+i]**(2*p-1)*B[n+i] for i in range(2*p))
        assert v(Q(q),p)==min(i+2*p*v(Q(R[n+i]),p) for i in range(2*p))
        w=Q(sum(comb(2*n,j)*p**j for j in range(n,2*n+1)),(p+1)**(2*n))
        x=Q(p-1,p+1)
        l=2*sum(x**(2*i+1)/(2*i+1) for i in range(n))
        assert v(w*l,p)>=n-(2*n).bit_length()
        z=-b/(2*q)-w*l/(p-1)
        u,h=v(Q(p+1),2),v(Q(p-1),2)
        ell=h if u==1 else 1+(2*n-1)*(1-u)
        assert v(w,2)==n.bit_count()-1-2*n*u
        assert v(l,2)==ell
        assert v(Q(q),2)==u
        assert -v(z,2)==2*n*u+1-n.bit_count()-ell+h
        print(p,n,(arb(z)-arb.const_euler()).str(5),v(z-prev,p) if prev else None,flush=True)
        prev=z


if __name__=='__main__':
    ctx.prec=120
    for p in (5,7):
        test(p,320)
