"""Positive blends with dyadic normalization and no primes above B^2."""
from math import prod, log, lcm
from flint import fmpq
from sympy import primerange


def blend(m):
    B = (3*m+1)//2
    H = fmpq(0)
    F = {}
    for i in range(1,4*m*m+1):
        H += fmpq(1,i)
        F[i] = H-fmpq(1,2*i)
    S = fmpq(0)
    mass = 0
    count = 0
    for N in range(2*m,B-1,-1):
        I = range(m,N+1)
        a = {i:prod(fmpq(i*i,i*i-j*j) for j in I if j!=i) for i in I}
        R = sum(a[i]*(2*F[i]-F[i*i]) for i in I)
        if N>B:
            P = prod(primerange((N-1)**2+1,N*N+1))
            def residue(value):
                v = P*value
                return int(v.p)*pow(int(v.q),-1,P)%P
            w = (-residue(S)*pow(residue(R),-1,P)-1)%P+1
            assert 1<=w<=P
        else:
            w = 2**mass.bit_length()-mass
        mass += w
        S += w*R
    Q = int((S/mass).q)
    assert mass&(mass-1)==0
    for p in primerange(B*B+1,4*m*m+1):
        assert Q%p
        count += 1
    return count, mass.bit_length()-1,log(Q)/m**2


def repair(m):
    assert m>=4
    I = range(m,2*m+1)
    a = {i:prod(fmpq(i*i,i*i-j*j) for j in I if j!=i) for i in I}
    F = [fmpq(0)]
    H = fmpq(0)
    for i in range(1,4*m*m+1):
        H += fmpq(1,i)
        F.append(H-fmpq(1,2*i))
    G = [2*F[i]-F[i*i] for i in range(2*m+1)]
    R = sum(a[i]*G[i] for i in I)
    bands = {i:prod(primerange(max(4*m,(i-1)**2)+1,i*i+1))
             for i in range(2,2*m+1)}
    T = 1 << ((sum(bands.values())+len(I)).bit_length()+9*m)
    weights = {i:int(a[i].p)*T//int(a[i].q) for i in I}
    S = sum(weights[i]*G[i] for i in I)
    mass = sum(weights.values())
    for i in range(2*m,1,-1):
        P = bands[i]
        if P==1:
            continue
        x,y = P*S,P*G[i]
        w = (-int(x.p)*int(y.q)*pow(int(x.q)*int(y.p),-1,P))%P
        S += w*G[i]
        mass += w
    assert abs(T-mass)*(1<<(9*m))<T
    result = (S+(T-mass)*G[1])/T
    Q = int(result.q)
    assert abs(result-R)<fmpq(1,1<<(9*m))
    assert all(Q%p for p in primerange(4*m+1,4*m*m+1))
    return T.bit_length()-1,log(Q)/m


def exact_grid(m, search=False):
    I = range(m,2*m+1)
    H = fmpq(0)
    F = [H]
    for n in range(1,4*m*m+1):
        H += fmpq(1,n)
        F.append(H-fmpq(1,2*n))
    G = [2*F[i]-F[i*i] for i in range(2*m+1)]
    R = sum(G[i]*prod(fmpq(i*i,i*i-j*j) for j in I if j!=i) for i in I)
    L = [1,1]
    for i in range(2,2*m+1):
        L.append(lcm(L[-1],int((G[i]-G[1]).q)))
    if search:
        from notes.gamma_laguerre_interval import dyadic
        primes = list(primerange(4*m+1,8*m+1))
        choices = [prod(primes[18:])]
        for p in primes[:18]:
            choices += [p*x for x in choices]
        num,den = int(R.p),int(R.q)
        rem,q = min((x*num%den,x) for x in choices if x>1)
        lo,hi = dyadic(7)
        gap = q*(fmpq(hi.numerator,hi.denominator)-R)
        assert fmpq(lo.numerator,lo.denominator)>R
        assert gap < fmpq(1,10**6)
        print(m,len(choices),log(q)/m,float(fmpq(rem,den)),float(gap))
    else:
        q = prod(primerange(4*m+1,10*m+1))
    assert L[-1]%q==0
    target = fmpq(int(R.p)*q//int(R.q),q)
    rest = target-G[1]
    weights = [0]*len(G)
    for i in range(2*m,2,-1):
        ratio = L[i]//L[i-1]
        unit = (G[i]-G[1])*L[i]
        assert unit.q==1 and (rest*L[i]).q==1
        weights[i] = int(rest*L[i])*pow(int(unit),-1,ratio)%ratio
        rest -= weights[i]*(G[i]-G[1])
    assert (rest*24).q==1
    weights[2] = int(rest*24)
    weights[1] = 1-sum(weights)
    assert sum(w*g for w,g in zip(weights,G))==target
    assert 0<=R-target<fmpq(1,q)
    return log(int(target.q))/m, max(abs(w).bit_length() for w in weights)


if __name__ == '__main__':
    for m in (8,16,32,64):
        print(m,blend(m),repair(m),exact_grid(m))
