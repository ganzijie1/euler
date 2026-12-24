"""Primitive exterior heights of the two diagonal Padé rows in the divided-power basis."""
from flint import fmpz_mat,fmpz
from math import comb,lcm


def run(p,k):
    common = lcm(*range(1,2*p))
    g = [0]+[(-1)**(i-1)*(k+1-k*2**i)*(common//i) for i in range(1,2*p)]
    def row(n):
        return [comb(n,j)*g[n-j] if j<=n else 0 for j in range(p+1)]
    kernel, dim = fmpz_mat([row(n) for n in range(p+1,2*p)]).nullspace()
    assert dim==2
    def solution(t):
        v = [kernel[i,t] for i in range(p+1)]
        a = [-sum(u*w for u,w in zip(row(n),v)) for n in range(p+1)]
        b = [common*u for u in v]
        return a+b
    s,t = solution(0),solution(1)
    gcd = fmpz(0)
    high = fmpz(0)
    for i in range(len(s)):
        for j in range(i):
            w = abs(s[i]*t[j]-s[j]*t[i])
            gcd = gcd.gcd(w)
            high = max(high,w)
    for n in range(2*p+1):
        w = sum(comb(n,i)*(s[i]*t[p+1+n-i]-t[i]*s[p+1+n-i])
                for i in range(max(0,n-p),min(n,p)+1))
        assert bool(w)==(n==2*p)
    return int((high//gcd).bit_length())


if __name__=='__main__':
    for p in [5,7,11,13,17,19,23,29,31,37,43,53,61,71,83,97,109,127]:
        b = run(p,2)
        print(p,b,round(b/p**2,4),flush=True)
