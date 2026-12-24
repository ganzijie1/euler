"""Test integer-valued polynomial weights against the original Jacobi rows."""
from math import comb
from fractions import Fraction


def weights(N,J,d,P):
    s0 = N+1-J
    v = [P(s0+i) for i in range(d+1)]
    w = [0]*(d+1)
    for k in range(d+1):
        b = v[0]*comb(N-d+k,k)
        for r in range(k,d+1):
            w[r] += (-1)**(r-k)*comb(d-k,r-k)*b
        v = [y-x for x,y in zip(v,v[1:])]
    return w


def test(N,J,d,P):
    w = weights(N,J,d,P)
    H = [Fraction(0)]
    for n in range(1,N+1):
        H.append(H[-1]+Fraction(1,n))
    A = sum(x*(H[N]+H[J-r]) for r,x in enumerate(w))
    C = []
    for j in range(J+1):
        t = J-j
        val = (-1)**j*comb(N,j)*sum(x*comb(N+t-r,N) for r,x in enumerate(w))
        assert val==(-1)**j*comb(N,j)*comb(N+t-d,N-d)*P(N+1-j)
        C.append(val)
    assert sum(C)==sum(w)
    assert A==sum(x*H[N-j] for j,x in enumerate(C))
    return sum(w)


if __name__=="__main__":
    count = 0
    for N in (30,73,120):
        for d in range(1,10):
            for P in (lambda s: comb(s,d),lambda s: comb(s,d-1),
                      lambda s: (s-N)*comb(s,d-1)):
                values = {test(N,J,d,P) for J in range(d,N+1,7)}
                assert len(values)==1
                count += len(range(d,N+1,7))
    print("Jacobi blocks",count)
