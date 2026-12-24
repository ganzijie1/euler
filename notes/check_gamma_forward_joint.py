from check_gamma_forward_unit import E,P,Q,u,power,compressed,move,rnd
from sympy import primerange,factorint,prevprime
from math import prod,lcm


def check(k,cut,a):
    K=2*k
    T=int(prevprime(k+1))**2
    L=lcm(*range(1,K+1))
    primes=list(primerange(2,K+1))
    middle=[p for p in primes if cut<p<=k]
    small=[p for p in primes if p<=cut]
    W=P([Q((-1)**i,i+1) for i in range(K)])
    V=P([1])
    for i in range(1,K):
        V-=P([(W*V)[i]]).left_shift(i)
    h=(a-1).bit_length()
    Y=(h+1)*E**(2**h)-h*E**(2**(h+1))
    X1=Y
    mod=prod(p**(K//(p-1)+4) if p in middle else power(p,K+1)//p for p in primes)
    for p in middle:
        J=(k//p+1)*p
        assert p*(p-1)>=J
        table={}
        for s in range((p+3)//4,p+1):
            for t in range((p+3)//4,p+1):
                table[s*t%p]=(s,t)
        hh=p.bit_length()-2
        b=1<<hh
        Xp=P()
        for i,w in enumerate(W.truncate(J)(u).coeffs(),1):
            s,t=table[i%p]
            Xp+=w*(E**(s*t)-E**(p*s)-E**(p*t)+2*E**(p*b)-2*hh*(E**(2*p*b)-E**(p*b)))
        d=p**(K//(p-1)+4)
        multiplier=(mod//d)*pow(mod//d,-1,d)
        X1+=multiplier*(Xp-Y)
    X=X1
    for p in small:
        q=power(p,K+1)//p
        if q*(p-1)<K:
            q*=p
        residue=(E**a*W(u)-X1)%(E**q-1)
        assert residue(1)==0
        h=(a+p-1)//p
        F=P()
        for j,x in enumerate(residue.coeffs()):
            b=j
            while b:
                i=(b*pow(p+1,-1,q)-h)%q+h
                F-=x*(E**i-E**(h+(-h)%q))
                b=i*p%q
        assert not (move(F,p,p+1)-residue)%(E**q-1)
        d=p**(2*K)
        other=prod(z**(2*K) for z in primes if z!=p)
        F=compressed(other*pow(other,-1,d)*F,h,K,L)
        X+=move(F,p,p+1)
    assert X(1)==1 and L%X.denom()==0
    assert not X.truncate(a) and X.degree()<=T
    logs={}
    for j,x in enumerate(X.coeffs()):
        if x:
            for p,b in factorint(j).items():
                logs[p]=logs.get(p,0)+b*x
    assert not any(logs.values())
    D=T-a
    X=X.right_shift(a)
    jet=P()
    for x in reversed(X.coeffs()):
        jet=(jet*(1+E)+x).truncate(K)
    U=(V*jet).truncate(K)
    for p in primes:
        J=(k//p+1)*p if p in middle else (K if p in small else k)
        assert U.truncate(J).denom()%p
        if p>k:
            assert X.denom()%p
        if p in middle:
            assert (p*X).denom()%p
    print(k,a,T,X.degree()+a,"all local checks passed",flush=True)
    return X,U,W,V


if __name__=='__main__':
    for k,a,cut in [(31,3,5),(43,5,7),(59,7,11)]:
        check(k,cut,a)
