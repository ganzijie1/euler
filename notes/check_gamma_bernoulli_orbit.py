from math import lcm
from flint import fmpq as Q, arb, ctx


def floors(n,m,a,b):
    # Sum floor((a*i+b)/m) for 0 <= i < n.
    total = 0
    while True:
        s,a = divmod(a,m)
        t,b = divmod(b,m)
        total += s*n*(n-1)//2+t*n
        n,b = divmod(a*n+b,m)
        if n == 0:
            return total
        m,a = a,m


def count(A,T,p,H):
    U = A+Q(1,2)
    m = lcm(int(U.denominator),int(T.denominator))
    b,a = int(U*m),int(T*m)
    j = (2*b)//m
    total = floors(H,m,a,b+a)+floors(H,m,-a,b-a)
    lower = H*j-total
    assert 0 <= lower <= H
    return H-(j%p==0)*(H-lower)-((j-1)%p==0)*lower


def check(limit=512):
    ctx.prec = 10*limit
    D = 4
    num,full,partial = 0,0,[]
    for d in range(1,limit+1):
        p = 4*lcm(D//4,d)//D
        D *= p
        if p==1 or d<8:
            continue
        h = d.bit_length()-1
        n = 1<<h
        v = d//2
        C = [D*Q.bernoulli(2*j)/(2*j) for j in range(1,v+1)]
        A = sum(C[j-1]*(1+h*(4**j-1))/n**(2*j) for j in range(1,d//3+1))
        T = sum(C[j-1]*(Q(1,(2*v)**(2*j))-Q(1,v**(2*j))) for j in range(1,v+1))
        H = int(arb(d).exp().floor().unique_fmpz())
        K = count(A,T,p,H)
        if d<=13:
            def w(z):
                return int((A+z*T+Q(1,2)).floor())
            assert K == sum((w(z)+w(-z))%p!=0 for z in range(1,H+1))
        num += 1
        if K == H:
            full += 1
        else:
            partial.append((d,round(float(arb(K)/H),6)))
        if d>=32:
            x = 2*(D//p)*arb.const_euler()
            target = min(arb(1),p*abs(x-(x+arb(1)/2).floor()))
            assert abs(arb(K)/H-target) < (-arb(d)/40).exp()
    print(num, "tests;",full,"full failure; other rates",partial)


if __name__ == "__main__":
    check()
