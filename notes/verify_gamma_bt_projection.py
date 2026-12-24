"""Lower bounds in the real space of exact logarithm cancellations."""
from flint import fmpq_mat, fmpq, arb, ctx
from verify_gamma_bt_short import columns

# Image indices from verify_gamma_bt_short.py, whose other HNF entries are 0 and 1.
indices = {
    53:233112969718312320,
    71:4197427524648712760,
    97:3455476906689991698591040200,
    127:540935885983877079719703577128,
    151:9388502514972506305989270113760,
    181:32716855529408771795945346661665405525600,
    211:631720012675187956708843125479186435307450400,
}


def projected_data(p):
    values, logs = columns(p)
    m = len(values)
    M = fmpq_mat([list(row) for row in logs])
    J = fmpq_mat([[1]*m, values])
    col = M*J.transpose()
    G = J*J.transpose()-col.transpose()*(M*M.transpose()).solve(col)
    norm = G[0,0]
    t = G[0,1]/norm
    gap = G[1,1]-t*t*norm
    assert norm>0 and gap>0
    return norm,t,gap


def measure(p, g):
    norm,t,gap = projected_data(p)
    best = 1/gap
    x = g*t
    u,v,w,y = 0,1,1,0
    while True:
        k = int(x.p)//int(x.q)
        u,v = v,u+k*v
        w,y = y,w+k*y
        cost1 = fmpq((g*y)**2)/norm
        if cost1 >= best:
            break
        best = min(best,cost1+(g*y*t-v)**2/gap)
        if x==k:
            break
        x = 1/(x-k)
    def log_rate(a):
        return (arb(a).log()/(2*(p-1))).str(8)
    return p, log_rate(best),log_rate(1/norm),log_rate(1/gap)


if __name__ == "__main__":
    ctx.prec=256
    for p,g in indices.items():
        print(*measure(p,g),flush=True)
