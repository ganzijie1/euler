"""Exact tests for a quadratic-cost variant of the prefix construction."""
from collections import Counter
from fractions import Fraction as Q
from math import gcd, lcm, prod
from sympy import factorint
from verify_gamma_sondow_explicitwindow import A, P, X, add


def test(J, scale):
    ell = J.bit_length() - 1
    assert J == 2**ell
    d = lcm(*range(1, 12*J+1))
    h = [0]
    for i in range(1, 12*J+1):
        h.append(h[-1]+d//i)

    def R(b):
        return sum(x*(h[i-1]+4*h[i]+h[i+1]) for i,x in b.items())

    # Move one batch from [2J, 3J) to [J, 2J). At each point cap
    # the number of copies at ceil(B*ell/J).
    vals = [R(P(i)) for i in range(J, 3*J)]
    a = R(A(J))
    for B in range(scale*J**2, (scale+1)*J**2):
        count, extra = divmod(B*ell,J)
        start = B*a-count*sum(vals[J:])-sum(vals[J:J+extra])
        end = B*a-count*sum(vals[:J])-sum(vals[:extra])
        target = start//d
        if end <= target*d:
            break
    else:
        raise ValueError("no integer in scanned intervals")
    b = Counter()
    add(b,A(J),B)
    rem = start-target*d
    for i in range(J):
        n = count + (i < extra)
        step = vals[i]-vals[i+J]
        assert step > 0
        move = min(n,rem//step)
        rem -= move*step
        add(b,P(J+i),-move)
        add(b,P(2*J+i),move-n)
    assert R(b) == target*d+rem
    blocks = [prod(range(i,i+6)) for i in range(J, 16*J+1)]
    D = lcm(*blocks)
    assert (rem*D)%(120*d) == 0
    z = -(rem*D//(120*d))
    v = [D//x for x in blocks]
    g = [0]
    for x in v:
        g.append(gcd(g[-1],x))
    assert g[-1] == 1
    mean = Q(z,sum(v))
    c = [0]*len(v)
    for i in range(len(v)-1,0,-1):
        mod = g[i]//g[i+1]
        c[i] = (z//g[i+1])*pow(v[i]//g[i+1],-1,mod)%mod
        z -= c[i]*v[i]
    assert z%v[0] == 0
    c[0] = z//v[0]
    # Use the unmodified coefficients to calculate all shifts.
    shifts = []
    residual = 0
    for i in range(len(c)-1):
        residual += (c[i]-mean)*v[i]
        shifts.append(round(residual/((J+i)*v[i])))
    for i,shift in enumerate(shifts):
        c[i] -= shift*(J+i)
        c[i+1] += shift*(J+i+6)
    for j,x in enumerate(c,J):
        add(b,X(j),2*(2*j+1)*x)
        add(b,X(j+2),-2*(2*j+9)*x)
    d = lcm(*range(1,max(b)+2))
    hsum = check = prefix = 0
    powers = Counter()
    low = B
    for i in range(1,max(b)+1):
        hsum += d//i
        check += b[i]*(6*hsum-d//(i*(i+1)))
        prefix += b[i]
        if i >= J:
            low = min(low,prefix)
        if b[i]:
            add(powers,factorint(i*(i+1)),b[i])
    assert check==target*d and prefix==B and not any(powers.values())
    print(J,B,target,low,max(map(abs,b.values())),flush=True)
    assert low>=0


if __name__ == "__main__":
    for k in range(5,9):
        test(2**k,4096)
