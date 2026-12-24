from verify_gamma_bernoulli_oddbinary import gram, reduce_form


def adjacent(x):
    k = int(x.p) // int(x.q)
    return k, k + 1


def prepare(G):
    c = G[1, 1]
    x, y = -G[0, 1]/c, -G[1, 2]/c
    A, B, C = G[0, 0]-c*x*x, G[0, 2]-c*x*y, G[2, 2]-c*y*y
    d = C-B*B/A
    assert d > 0
    u, v, _ = reduce_form(x, A, c)
    det = u[0]*v[1]-u[1]*v[0]
    r, w = -B/A, y-x*B/A
    alpha, beta = (r*v[1]-w*v[0])/det, (w*u[0]-r*u[1])/det
    def dot(i, j):
        return A*i[0]*j[0]+c*(i[1]-x*i[0])*(j[1]-x*j[0])
    p, b, q = dot(u,u), dot(u,v), dot(v,v)
    assert p <= q and 2*abs(b) <= p
    def closest(t):
        choices = []
        for j in adjacent(t*beta):
            for i in adjacent(t*alpha+(t*beta-j)*b/p):
                s, a = [i*l+j*m for l,m in zip(u,v)]
                val = A*s*s+2*B*s*t+C*t*t+c*(a-x*s-y*t)**2
                choices.append((val, s, a))
        return min(choices)
    return closest, p


if __name__ == '__main__':
    for n in (27,39,51,63,75,87,99,111,123,147):
        G = gram(n, third=True)
        closest, p = prepare(G)
        val, s, a = closest(1)
        z = s,a,1
        assert val == sum(z[i]*G[i,j]*z[j] for i in range(3) for j in range(3))
        print(n,s,a,float(val),float(val/p),flush=True)
