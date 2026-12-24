"""Integer relations among translated kernels, with exact scalar projections."""
from math import comb, gcd, lcm
from flint import fmpz_mat


def trial(d, width=None):
    if width is None:
        width = d+2
    N = d+width+1
    L = lcm(*range(1,2*N+1))
    H = [0]
    s=0
    for i in range(1,2*N+1):
        s += L//i
        H.append(2*s - L//i)
    row = [i**d*(H[2*i]-H[i]) for i in range(1,N+1)]
    for j in range(d+1):
        row = [b-a for a,b in zip(row,row[1:])]
    g = gcd(*row)
    assert g
    x = [a//g for a in row]
    scale = 2**(max(abs(a) for a in x).bit_length()+width+10)
    mat = fmpz_mat([[int(i==j) for j in range(width)] + [a*scale] for i,a in enumerate(x)])
    basis = mat.lll().tolist()
    assert sum(bool(t[-1]) for t in basis)==1
    z = next(t for t in basis if t[-1])
    assert abs(z[-1])==scale
    b = [int(t)*int(z[-1]//scale) for t in z[:-1]]
    assert sum(r*v for r,v in zip(row,b))==g
    return (d,width,(g//gcd(g,2*L)).bit_length(),max(abs(a) for a in x).bit_length(),
            max(abs(int(a)).bit_length() for r in basis if not r[-1] for a in r[:-1]),
            max(abs(a).bit_length() for a in b))


if __name__=='__main__':
    for d in (4,8,12,16,24,32,48,64,80,96):
        print(*trial(d),flush=True)
