from flint import fmpq as Q, fmpq_mat, fmpq_poly
from math import comb
import sys

sizes = [int(x) for x in sys.argv[1:]] or list(range(1,21))
a=[Q(0),Q(1)]
e=[Q(1)]
for i in range(1,3*max(sizes)):
    e.append(sum(j*a[j]*e[i-j] for j in range(1,i+1))/i)
    a.append(sum(a[j]*e[i+1-j] for j in range(1,i+1))/i)
c=[j*v for j,v in enumerate(a)]

def above(f,t):
    return all(v>=0 for v in f(fmpq_poly([t,1])).coeffs())

for m in sizes:
    k = m if m%2 else m-1
    h = [-sum(Q(1,j) for j in range(1,k+1))]+[Q((-1)**(j+1)*comb(k,j),j) for j in range(1,k+1)]
    b = [sum(u*c[j+i] for j,u in enumerate(h)) for i in range(2*m+1)]
    def matrix(t):
        return fmpq_mat([[t[i+j] for j in range(m+1)] for i in range(m+1)])
    f=matrix(c).solve(matrix(b)).charpoly()
    l,r=Q(0),Q(4)
    assert not above(f,l) and above(f,r)
    for _ in range(36):
        t=(l+r)/2
        if above(f,t):
            r=t
        else:
            l=t
    assert (r-l)*m<1
    t=min(Q(int(l*d)+1,d) if above(f,Q(int(l*d)+1,d)) and f(Q(int(l*d)+1,d)) else Q(int(l*d)+2,d) for d in range(1,m+1))
    assert above(f,t) and f(t)
    hit=not above(f,t-Q(2,m*m))
    print(m, l, r, t, 'hit' if hit else 'miss',flush=True)

