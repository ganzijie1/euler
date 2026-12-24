from fractions import Fraction as Q
from math import lcm, prod


def test(n,h):
    power = lcm(*range(1,4*n+1))*2
    delta = Q(round(Q(power,n**h)), power)
    den = 1
    steps = []
    for j in range(2*n+2,12*n+1):
        v = prod(range(j,j+h+1))
        extra = lcm(den,v)
        r = extra//den
        if steps:
            assert (j+h)%r==0
        if r>1:
            steps.append((j,r,extra//v))
        den = extra
    assert den%power==0
    t = int(delta*den)
    out = {}
    for j,r,f in reversed(steps):
        u = (t*pow(f,-1,r))%r
        if t<0 and u:
            u -= r
        if j==2*n+2:
            u=t
        assert (t-u*f)%r==0
        t=(t-u*f)//r
        if u:
            out[j]=u
    assert not t
    assert sum(Q(u,prod(range(j,j+h+1))) for j,u in out.items())==delta
    return len(out),max(abs(u) for u in out.values()),delta.denominator.bit_length()


if __name__=='__main__':
    for n in (32,64,128,256,512,1024):
        print(n,[test(n,h) for h in (4,6,8)],flush=True)
