"""Exact upper bounds for the mass of indices s with B_s=0."""
from fractions import Fraction as F


def cost(n):
    return F(1,n*(n+1))


def certify_tail(r,x,L):
    for a in range(r):
        numerator,denominator = [F(0)],[F(1)]
        for h in range(a+1,r):
            c = sum(2**i*u for i,u in enumerate(x) if h%(2**i)==0)
            def shift(f):
                return [u*(r*L+h)+v for u,v in zip(f+[0],[0]+f)]
            numerator = [u+c*v for u,v in zip(shift(numerator),denominator+[0])]
            denominator = shift(denominator)
            assert numerator[0] and all(u*numerator[0]>=0 for u in numerator)


def certificate():
    L = 128
    H = [F(0)]
    for n in range(1,16*(L+1)):
        H.append(H[-1]+F(1,n))
    x = [F(1)]
    used = F(0)
    for j in range(1,5):
        r = 2**j
        for m in range(1,L+1):
            row = [sum(a*H[s>>i] for i,a in enumerate(x))
                   for s in range(m*r,(m+1)*r)]
            assert len(set(row)) == r
        certify_tail(r,x,L)
        saved = used+cost(r+int(j<4))+sum(cost(m*r) for m in range(2,L+1))+F(1,L*r*r)
        print("prefix",x, "lower bound",float(1-saved))
        assert 1-saved > F(7625,10000)
        used += cost(r)
        x.append(-sum(a*H[r>>i] for i,a in enumerate(x)))
    assert 1-sum(cost(2**j) for j in range(1,18)) < F(7645,10000)


if __name__ == "__main__":
    certificate()
