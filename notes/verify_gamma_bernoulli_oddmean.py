from verify_gamma_bernoulli_oddbinary import gram, reduce_form
from math import lcm
from fractions import Fraction


def check(n):
    G = gram(n, third=True, fifth=True)
    c = G[1, 1]
    x = -G[0, 1]/c
    u, v, _ = reduce_form(x, G[0, 0]-c*x*x, c)
    scale = lcm(*(int(G[i,j].q) for i in range(4) for j in range(4)))
    M = [[int(G[i,j]*scale) for j in range(4)] for i in range(4)]
    def dot(w, z):
        return sum(a*b*M[i][j] for i,a in enumerate(w) for j,b in enumerate(z))
    p, b, q = dot(u,u), dot(u,v), dot(v,v)
    det = p*q-b*b
    assert 0 < p <= q and 2*abs(b) <= p
    T = int(n**0.6)
    assert T**5 <= n**3 < (T+1)**5
    total = residual = 0
    for t in range(1,T+1):
        for k in range(1,T+1):
            z = (0,0,t,k)
            d,e,f = dot(u,z), dot(v,z), dot(z,z)
            y = b*d-p*e
            a = y//det
            longitudinal = min((y-j*det)**2 for j in (a,a+1))
            rem = det*f-q*d*d+2*b*d*e-p*e*e
            best = None
            for j in (a,a+1):
                h = -(b*j+d)//p
                for i in (h,h+1):
                    w = (i*u[0]+j*v[0],i*u[1]+j*v[1],t,k)
                    value = dot(w,w)
                    assert p*(det*value-rem)==(y-j*det)**2+det*(p*i+b*j+d)**2
                    best = value if best is None else min(value,best)
            diff = p*(det*best-rem)-longitudinal
            assert 0 <= 4*diff <= det*p*p
            total += best
            residual += diff
    r2 = Fraction(p*p,det)
    theta = Fraction(abs(b),p)
    theory = 1-r2*theta**2*(1-theta)**2
    average = Fraction(12*p*total,det*T*T)
    adjusted = Fraction(12*residual,det*p*p*T*T)
    return [round(float(z),6) for z in (r2,average,1+r2*theory,adjusted,theory)]


if __name__=='__main__':
    for n in (27,39,51,63,75,87,99,111,123,147,171):
        print(n,*check(n),flush=True)
