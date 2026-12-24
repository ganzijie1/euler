from math import factorial
from flint import fmpq_series as S, fmpq as Q, ctx


def order(v,p):
    if not v:
        return 10**6
    def count(a):
        r = 0
        while not a%p:
            a //= p
            r += 1
        return r
    return count(int(v.p))-count(int(v.q))


def test(n,cut):
    ctx.cap = n+2
    w = S([0,1])
    H = [Q(0)]
    for j in range(1,n+2):
        H.append(H[-1]+Q(1,j))
    I = S([Q(1,factorial(i)**2) for i in range(n+2)])
    g = 2*S([H[i]/factorial(i)**2 for i in range(n+2)])/I
    W = w*(-g).exp()
    Z = W.reversion()
    T = (w*(-2*w+w**2/2).exp()).reversion()
    P = T**2/2+T**3/3+T**12/12
    asin_factor = S([Q(factorial(2*j),4**j*factorial(j)**2*(2*j+1))
                     for j in range(n//8+1)])(T**8)
    B = (-3*(1-T).log()-(1-P).log()+asin_factor.log())**2/16
    D = B-S([B[j] for j in range(cut+1)])
    U = Z+D
    V = U.reversion()
    assert all(U[j]>0 and D[j]>=0 and (16*factorial(j)*D[j]).q==1
               for j in range(1,n+1))
    assert all(V[j]==W[j] and U[j]==Z[j] for j in range(cut+1))
    for p in (2,3,5,7,11,13,17,19):
        if p<5:
            for j in range(1,n+1):
                assert order(V[j]-W[j],p)+2*(j-1)//(p-1)>0
                assert order(U[j]-Z[j],p)+2*(j-1)//(p-1)>0
        else:
            j = p
            while j<n:
                for X in (U,V):
                    assert order(X[j+1],p)*p*(p-1)+j*(3*p-2)==p
                j *= p
    print(n,cut,"ok")


def prescribed(q,n=135,cut=31):
    ctx.cap = n+4
    w = S([0,1])
    rest = q-Q(277,240)
    assert 0<=rest<=Q(1,1000)
    F = w+w**2/2-w**3/3-w**4/16+w**5/20
    C = Q(1,4)
    j = 6
    while rest:
        b = (rest*factorial(j+1)).floor()
        c = Q(b,factorial(j-1))
        F += c*(w**j/j-w**(j+1)/(j+1))
        rest -= c/(j*(j+1))
        C -= c
        j += 1
    assert j<=n and sum(F.coeffs())==q
    T = (w*(-F).exp()).reversion()
    def correction(i):
        return S([1]) if i>n+2 else 1-(1-Q(1,i))*T**int(i)
    ratio = 8/C
    P = correction(ratio.p)
    R = correction(ratio.q)
    arcsine = S([Q(factorial(2*j),4**j*factorial(j)**2*(2*j+1))
                 for j in range(n//8+1)])(T**8)
    D = (-2*(1-T).log()-P.log()+R.log()+arcsine.log())**2/16
    H = [Q(0)]
    for i in range(1,n+2):
        H.append(H[-1]+Q(1,i))
        assert (16*factorial(i)*D[i]*2**(i//2)).q == 1
    I = S([Q(1,factorial(i)**2) for i in range(n+2)])
    W = w*(-2*S([H[i]/factorial(i)**2 for i in range(n+2)])/I).exp()
    Z = W.reversion()
    U = S([Z[i] if i<=cut else (-1)**(i+1)*W[i]+D[i] for i in range(n+1)])
    V = U.reversion()
    assert all(U[i]>0 for i in range(1,n+1))
    for p in (2,3,5,7,11,13,17,19):
        for X in (U,V):
            if p<=3:
                assert all(order(X[i],p)+2*(i-1)//(p-1)>=0 for i in range(1,n+1))
            else:
                i = p
                while i<n:
                    assert order(X[i+1],p)*p*(p-1)+i*(3*p-2)==p
                    i *= p
    print(q,ratio,"ok")


if __name__ == "__main__":
    test(135,8)
    test(135,31)
    for q in (Q(277,240),Q(277,240)+Q(1,1000),Q(115443,100000)):
        prescribed(q)
