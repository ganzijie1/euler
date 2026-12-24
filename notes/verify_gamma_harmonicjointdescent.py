from fractions import Fraction as F
from math import comb, gcd
from sympy import primerange

def check(grid,N,J):
    bound = 2*max(grid)**2
    H = [F(0)]
    for i in range(1,bound*N+1):
        H.append(H[-1]+F(1,i))
    z = {b:[2*H[b*i]-H[b*b*i]-F(2*b-1,b*b)*H[i] for i in range(2*N+1)] for b in grid}
    target = {b:v[N]+v[N-1]-v[1] for b,v in z.items()}
    layers = [[] for _ in range(N+1)]
    for p in primerange(bound+1,bound*N+1):
        for b in grid:
            B = 2*b*b
            q = p
            while q <= B*N:
                layers[(q+B-1)//B].append((p,q,b))
                q *= p
    count = 0
    for j in range(N,J,-1):
        h = j//2
        delta = {b:sum((-1)**i*comb(h,i)*(v[j-h+i]-v[2*(j-h+i)]) for i in range(h+1)) for b,v in z.items()}
        c = 0
        m = 1
        for p,q,b in layers[j]:
            u,v = q*target[b],q*delta[b]
            assert gcd(m,p)==1 and u.denominator%p and v.denominator%p
            c += m*((-u.numerator*v.denominator*pow(u.denominator*v.numerator,-1,p)-c)*pow(m,-1,p)%p)
            m *= p
            count += 1
        for b in grid:
            target[b] += c*delta[b]
            for p,q in [(p,q) for p,q,row in layers[j] if row==b]:
                assert target[b].denominator%q!=0
    for b in grid:
        for p in primerange(bound+1,2*b*b*N+1):
            q = p
            while q <= 2*b*b*J:
                q *= p
            assert target[b].denominator%q!=0
    return count

print(sum(check(grid,N,5) for grid,N in [([2,3,4],51),([3,4,5,6],40),([4,5,7],29)]),'joint layers')
