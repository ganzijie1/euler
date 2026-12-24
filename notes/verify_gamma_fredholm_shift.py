from math import comb
from fractions import Fraction
from sympy import bernoulli

def val(n,p):
    if not n:
        return 1000
    v=0
    while n%p==0:
        n//=p
        v+=1
    return v

def data(p,h,width=None):
    q=p**h
    prec=4*h+5
    mod=p**prec
    def frac(x):
        return x.numerator*pow(x.denominator,-1,mod)%mod
    terms=[frac(Fraction(bernoulli(2*k))*p**(2*k)/(2*k*(2*k-1))) for k in range(1,prec+1)]
    G=[0]
    for j in range(1,q):
        u=j//p**val(j,p)
        log=(pow(u,mod*(p-1),mod*mod)-1)//mod*pow(p-1,-1,mod)%mod
        y=pow((q//(j//u)//p)*pow(u,-1,mod),2,mod)
        R=0
        for c in reversed(terms):
            R=(R+c)*y%mod
        G.append(-2*j*(log+R)%mod)
    G.extend([-x for x in G[:0:-1]])
    weights=[]
    w=-1
    for i in range(q+1):
        weights.append(w%mod)
        w=-w*(q-i)//(i+1)
    stop=(q+1)//2
    start=1 if width is None else stop-width
    return [sum(w*G[i-b] for i,w in enumerate(weights))%mod for b in range(start,stop)]

if __name__=='__main__':
    for p,h in [(5,2),(5,3),(5,4),(7,1),(7,2),(7,3),(11,2),(13,2)]:
        V=data(p,h)
        q=p**h
        J=14*q//25 if p==5 else (q+q//p)//2
        # Invert the q-th difference with zero error at the original nodes.
        w=sum(comb(q+s-1,s)*v for s,v in enumerate(V[q-J-1:]))
        assert w%q==0
        if p==5:
            assert (w//q)%625==500
        else:
            assert (w//q)%p==p-2
        print(p,h,J,val(w,p)-h)

    for p,h in [(5,3),(5,4),(7,3),(11,3),(5,6),(5,7)]:
        q=p**h
        m=q//2
        radius=(p**((h+1)//2)+1)//2
        width=m if h<6 else radius
        V=data(p,h,width)
        checked=0
        first=None
        inverse=[comb(q+s-1,s) for s in range(width)]
        for k in range(1,width+1):
            J=m+k
            t=val(J,p)
            s=h-t
            if s<3:
                continue
            w=sum(d*v for d,v in zip(inverse,V[-k:]))
            assert w%q==0
            error=w//q
            assert (12*(J//p**t)**2*error+p**(2*s-1))%p**(2*s)==0
            if first is None and val(error,p)<=h-1:
                first=k
            checked+=1
        if h>=6:
            assert first==radius
        print('radius',p,h,checked,first)
