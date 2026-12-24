"""Search for small weighted log integrals in the divided power basis."""
from math import comb, lcm, gcd
from mpmath import mp
from flint import fmpz_mat, arb, ctx


def certify(row,shifted=False):
    d = len(row)//2
    ctx.dps = 6*d+50
    c = 2 - arb(1)/d
    if shifted:
        row = row.copy()
        h=arb(0)
        for j in range(d):
            row[d+j]-=row[j]*h
            h+=arb(1)/(j+1)
    psi = -arb.const_euler()-c.log()
    tri = arb.pi()**2/6
    total = arb(0)
    for k in range(2*d-1):
        for i in range(max(0,k-d+1),min(k+1,d)):
            j = k-i
            total += (d*comb(k,i)/c**(k+1))*(
                (row[i]*psi+row[d+i])*(row[j]*psi+row[d+j])+tri*row[i]*row[j])
        psi += arb(1)/(k+1)
        tri -= arb(1)/(k+1)**2
    return total.sqrt()


def run(n,shifted=False):
    mp.dps = 5*n + 60
    d = n + 1
    size = 2*d + int(not shifted)
    c = 2 - mp.mpf(1)/d
    r = lcm(*range(1, d))
    h = [0]
    for j in range(1, d):
        h.append(h[-1] + r//j)
    constraint = h + [0]*d + [-r]
    if shifted:
        constraint=[0]*size
    psi = [mp.digamma(k+1)-mp.log(c) for k in range(2*d)]
    tri = [mp.psi(1,k+1) for k in range(2*d)]
    scale = 10**(3*n+25)
    def entry(i,j):
        value = constraint[i]*constraint[j]*scale*1000
        if max(i,j) == 2*d:
            return value
        k = i%d+j%d
        part = (psi[k]**2+tri[k],psi[k],1)[i//d+j//d]
        if shifted:
            hi=mp.mpf(h[i])/r if i<d else 0
            hj=mp.mpf(h[j])/r if j<d else 0
            part-=hi*(psi[k] if j<d else 1)+hj*(psi[k] if i<d else 1)-hi*hj
        return value + int(mp.nint(scale*d*comb(k,i%d)*part/c**(k+1)))
    gram = fmpz_mat([[entry(i,j) for j in range(size)] for i in range(size)])
    reduced, change = gram.lll(transform=True,rep='gram',gram='exact')
    first = None
    rows = change.tolist()
    for j in sorted(range(size),key=lambda j:reduced[j,j]):
        row = list(map(int,rows[j]))
        b = sum(row[:d])
        if not b or sum(x*y for x,y in zip(row,constraint)):
            continue
        a = sum(row[d:2*d])+(0 if shifted else row[-1])
        if shifted and gcd(a,b)!=1:
            continue
        if first and first[0]*b == first[1]*a:
            continue
        bound = certify(row,shifted)
        error = abs(a-b*arb.const_euler())
        assert error > 0 and bound > error
        print(n,a,b,bound.str(10),error.str(10),flush=True)
        if first:
            return first[2],row
        first = a,b,row


if __name__ == '__main__':
    for degree in [4,8,12,16,20,24,32]:
        run(degree)
