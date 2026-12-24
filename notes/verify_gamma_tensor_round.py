"""Build and reduce exact two-axis solutions. Smaller intervals than asymptotic proof."""
from flint import fmpz_mat as Z, fmpq_mat as Q, fmpq, arb, ctx
from math import comb,lcm,factorial


def nearest(A):
    return Z([[int(round(x)) for x in r] for r in A.tolist()])


def test(d):
    m = 2*d
    I = list(range(m,4*m+1))
    n = len(I)
    L = lcm(*I)
    V = Z([[(L//i)**h for i in I] for h in range(1,d+1)])
    D = Z([[int(i==j)-int(i==0) for j in range(1,n)] for i in range(n)])
    H,T = (V*D).transpose().hnf(transform=True)
    B = D*Z(T.tolist()[:d]).transpose()
    R = (V*B).tolist()
    pairs = [(i,j) for i in range(d) for j in range(i+1)]
    G,U = Z([[row[i]*row[j] for row in R] for i,j in pairs]).hnf(transform=True)
    a = (m-1).bit_length()
    c = Z([[int(i==2**a)*(a+1)-int(i==2**(a+1))*a] for i in I])
    coeff = Z(G.tolist()[:d]).transpose().solve(Z([[x*x] for x in (V*c).entries()]))
    assert all(q.denominator==1 for q in coeff.entries())
    H0 = Z(U.tolist()[:d]).transpose()*nearest(coeff)
    W = c*c.transpose()
    R0 = Z(d,d)
    for (i,j),w in zip(pairs,H0.entries()):
        R0[i,j] = w
    W -= B*R0*B.transpose()
    raw = max(abs(int(x)).bit_length() for x in W.entries())
    v = Q([[fmpq((-1)**(d-k)*i**d,factorial(k)*factorial(d-k)) if k<=d else 0]
            for k,i in enumerate(I)])
    goal = Q(c*c.transpose())-(Q(c)-v)*(Q(c)-v).transpose()
    A = Q(W)-goal
    J = Z([[int(i==2*j) for j in I] for i in I])
    E = Z([[int(i==j)-int(i==0) for j in range(1,d+1)] for i in range(n)])
    M = Q(V*E).inv()
    residual = V*A*V.transpose()
    for i in range(d):
        for j in range(d):
            if i==j:
                assert not residual[i,j]
            else:
                residual[i,j] /= fmpq(1,2**(i+1))-fmpq(1,2**(j+1))
    S = M*residual*M.transpose()
    for C in [E*S*E.transpose(),E*nearest(S)*E.transpose()]:
        Z0 = J*C-C*J.transpose()
        if isinstance(C,Q):
            A -= Z0
        else:
            W -= Z0
    P = Z([[(-1)**(i-j)*comb(d+1,i-j)*x**d if j<=i<=j+d+1 else 0
            for j in range(n-d-1)] for i,x in enumerate(I)])
    G = Q(V*E).inv()
    A0 = E*G*V*A
    left = Q(Z([r for r in P.tolist()[d+1:]])).inv()
    def reduce(Y):
        C = left*Q(Y.tolist()[d+1:])
        assert P*C==Y
        C = nearest(Q([r[1:] for r in C.tolist()]))*D.transpose()
        return P*C
    W -= reduce(A-A0)+reduce(A0.transpose()).transpose()
    assert W*Z([[1]]*n)==c and W.transpose()*Z([[1]]*n)==c
    assert all(not (V*W*V.transpose())[i,i] for i in range(d))
    vals = {}
    for i,r in zip(I,W.tolist()):
        for j,x in zip(I,r):
            vals[i*j] = vals.get(i*j,0)+int(x)
    A = H = fmpq(0)
    for i in range(1,max(vals)+1):
        H += fmpq(1,i)
        if vals.get(i):
            A += vals[i]*(H-fmpq(1,2*i))
    ctx.prec = 256
    print(d,raw,max(abs(int(x)).bit_length() for x in W.entries()),
          int(A.denominator).bit_length(),(arb.const_euler()-arb(A)).str(6),flush=True)


if __name__=='__main__':
    for d in (2,4,6,8,10):
        test(d)
