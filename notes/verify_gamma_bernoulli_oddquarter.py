from verify_gamma_bernoulli_oddbinary import gram, reduce_form
from math import lcm


def counts(n, power=(3,5)):
    G = gram(n, third=True, fifth=True)
    c = G[1,1]
    x = -G[0,1]/c
    u,v,_ = reduce_form(x,G[0,0]-c*x*x,c)
    scale = lcm(*(int(G[i,j].q) for i in range(4) for j in range(4)))
    M = [[int(G[i,j]*scale) for j in range(4)] for i in range(4)]
    def dot(w,z):
        return sum(a*b*M[i][j] for i,a in enumerate(w) for j,b in enumerate(z))
    p,b,q = dot(u,u),dot(u,v),dot(v,v)
    det = p*q-b*b
    assert det>0 and p<=q and 2*abs(b)<=p
    a,bexp = power
    T = int(n**(a/bexp))
    while (T+1)**bexp<=n**a:
        T += 1
    assert T**bexp<=n**a<(T+1)**bexp
    full = projected = 0
    for t in range(1,T+1):
        for k in range(1,T+1):
            z = (0,0,t,k)
            d,e,f = dot(u,z),dot(v,z),dot(z,z)
            floor_j = (b*d-p*e)//det
            vals = []
            for j in (floor_j,floor_j+1):
                floor_i = -(b*j+d)//p
                for i in (floor_i,floor_i+1):
                    val = p*i*i+2*b*i*j+q*j*j+2*d*i+2*e*j+f
                    w = (i*u[0]+j*v[0],i*u[1]+j*v[1],t,k)
                    assert val==dot(w,w)
                    vals.append(val)
            rem = det*f-q*d*d+2*b*d*e-p*e*e
            assert 0<rem<=det*min(vals)
            full += 4*p*min(vals)>det
            projected += 4*p*(det*min(vals)-rem)>det*det
    return T*T,full,projected


if __name__=='__main__':
    for n in (27,39,51,63,75,87,99,111,123,147):
        print(n,*counts(n),flush=True)
