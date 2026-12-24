"""Compare local negative indices in an orthonormal polynomial basis."""
import numpy as np
from scipy.linalg import eigvalsh
from threadpoolctl import threadpool_limits
from check_gamma_laguerre_pencil import moments, minors


def pencil(n):
    idx = np.arange(n+2)
    gap = abs(idx[:,None]-idx)
    r = -1.0/np.maximum(gap, 1)
    np.fill_diagonal(r, np.r_[0, np.cumsum(1.0/idx[1:])])
    # Laguerre multiplication by x-1, with one extra row before compression.
    a = 2*idx[:,None]*r
    a[1:] -= idx[1:,None]*r[:-1]
    a[:-1] -= idx[1:,None]*r[1:]
    j = np.diag(2*idx)-np.diag(idx[1:],1)-np.diag(idx[1:],-1)
    a = a[:-1,:-1]
    assert np.max(abs(a-a.T)) < 1e-9
    return a, j[:-1,:-1]


def run():
    a,j = pencil(28)
    tested = 0
    for k in range(-26,39):
        signs = list(minors(list(moments(k,13,28)),28))
        assert (len(signs)==29 and signs[-1]>0) == bool(eigvalsh(a-k/13*j)[0]>0)
        tested += 1
    print(tested, "exact comparisons")
    for n in (64,256,1024,2048):
        a,j = pencil(n)
        vals = eigvalsh(j,a-np.euler_gamma*j)
        gaps = 1/vals[np.abs(vals)>1e-7]
        offsets = []
        for sign in [-1,1]:
            near = np.sort(sign*gaps[sign*gaps>0])[:4]
            offsets.append(sign*near)
            print(n, sign, np.round(abs(np.expm1(sign*near/2))*2*np.sqrt(n)/np.pi,6))
        print("normalized midpoint bias",
              np.round(-2*n*sum(offsets)/(np.arange(1,5)*np.pi)**2,6))


if __name__ == "__main__":
    with threadpool_limits(limits=1):
        run()
