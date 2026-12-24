from fractions import Fraction as F
from sympy import primerange
from flint import arb, ctx


def test(k):
    N = 1 << (k+6)
    b = [1,-40,528,-2560,4096,0]
    a = [(k+i+3)*b[i]-(k+i+1)*b[i-1] for i in range(6)]
    G = [F(0)]
    for j in range(1,N):
        G.append(G[-1]+(F(2,j) if j%2 else 0))
    V = sum(a[i]*G[N>>(5-i) if i<5 else N-1] for i in range(6))/2025
    assert V.numerator % (1<<(2*k+2)) == 1<<(2*k+1)
    total = dropped = 0
    for p in primerange(7,N):
        p = int(p)
        if p**3 <= N**2:
            continue
        s = N//p
        block = sum(a[i]*G[s>>(5-i)] for i in range(6))
        assert block and (2025*p*V-block).numerator % p == 0
        assert (V.denominator%p==0) == (block.numerator%p!=0)
        total += 1
        dropped += block.numerator%p==0
    print(k,total,dropped)


def asymptotic(k):
    ctx.prec = 8*k+100
    half = arb("0.5")
    g = [(half+2**j).digamma()-half.digamma() for j in range(k,k+6)]
    u = [(k+j+3)*g[j]-(k+j+2)*g[j+1] for j in range(5)]
    for c in (4,4,16,16):
        u = [(c*y-x)/(c-1) for x,y in zip(u,u[1:])]
    ratio = (u[0]-arb.const_euler())*2**(6*k+25)/(31*k)
    assert 1 < ratio < 1+4/arb(k)
    print(k,float(ratio))


if __name__=="__main__":
    for k in (2,4,6,8):
        test(k)
    for k in (16,64,256,1024):
        asymptotic(k)
