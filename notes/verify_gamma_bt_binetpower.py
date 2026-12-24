"""Check divisibility of the filtered p-power harmonic sequence."""
from math import gcd


def check(p, L, nmax=6):
    J = 2*L-2
    loss = 0
    while J >= p:
        J //= p
        loss += 1
    power = L*(L-1)-loss
    mod = p**(power+3)
    blocks = [[0]*L for _ in range(nmax)]
    for i in range(L):
        length = p**(i+1)
        value = 0
        for n in range(nmax):
            for t in range(n*length+1,(n+1)*length+1):
                if t % p:
                    value = (value+p*pow(t,-1,mod)) % mod
            blocks[n][i] = value
    for row in blocks:
        for i in range(1,L-1):
            row = [(b-p**(2*i)*a) % mod for a,b in zip(row,row[1:])]
        assert len(row)==2
        assert gcd(*row,mod) % p**power == 0
    return len(blocks)


if __name__ == "__main__":
    count = sum(check(p,L) for p,last in ((2,11),(3,8),(5,5),(7,4))
                for L in range(2,last+1))
    print(count,"filtered rays passed")
