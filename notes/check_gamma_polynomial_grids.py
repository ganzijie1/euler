"""Small exact examples of the multiple-grid lifting argument."""
from collections import defaultdict
from fractions import Fraction as Q
from math import lcm
from flint import fmpq_poly as Poly, fmpq_mat, fmpq
from sympy import factorint

X=Poly([0,1])


def power(i,H):
    r,b=Poly([1]),X
    while i:
        if i%2:
            r=r*b%H
        b=b*b%H
        i//=2
    return r


def make(d,strong=False):
    # Bounded coefficients suffice. Include a noncyclotomic factor.
    U=Poly([1,-1,-1])
    for i in range(1,d+2):
        U*=1-X**i
    R=U.degree()
    if U[R]<0:
        U=-U
    polys=[U]
    bez=[Poly([1])]
    H=U
    for i in range(2,R+2):
        V=U(X**i)
        if V%H:
            H,s,t=H.xgcd(V)
            polys.append(V)
            bez=[b*s for b in bez]+[t]
    assert sum((u*b for u,b in zip(polys,bez)),Poly([]))==H
    assert not H%((X-1)**(d+1))
    J=lcm(*range(1,R+1))
    Y=power(J,H)-1
    term=Poly([1])
    L=Poly([])
    for i in range(1,R+1):
        term=term*Y%H
        L+=term*fmpq((-1)**(i-1),i*J)
    M=J*J if strong else int(L.denom())
    assert (J*J)%M==0
    # Exact minimum Euclidean norm representative of the jet.
    n=2*R
    def column(poly):
        return [poly[j] for j in range(H.degree())]
    T=fmpq_mat([column(power(j,H)) for j in range(n)]).transpose()
    F=Poly((T.transpose()*(T*T.transpose()).solve(
           fmpq_mat(H.degree(),1,column(L)))).entries())
    assert F%H==L
    parts=[int(p**e) for p,e in factorint(M).items()]
    c=[pow(M//b,-1,b) for b in parts]
    c.append(1-sum(v*(M//b) for v,b in zip(c,parts)))
    assert c[-1]%M==0
    c[-1]//=M
    parts.append(1)
    out=defaultdict(int)
    for v,b in zip(c,parts):
        if strong:
            Hb=H(X**b)
            Y=power(J,Hb)-1
            term=Poly([1])
            L=Poly([])
            for i in range(1,R+1):
                term=term*Y%Hb
                L+=term*fmpq((-1)**(i-1),i*J)
        step=b if strong else 1
        W=M*v*L-v*(M//b)*F(X**b)
        assert W%H==0
        W0=Poly([])
        for u,t in zip(polys,bez):
            vals=(W//H*t).coeffs()
            W0+=u*Poly([step*round(Q(int(a.p),int(a.q)*step)) for a in vals])
        C=M*v*L-W0
        assert C.denom()==1
        for j,a in enumerate(C.coeffs()):
            out[Q(j,b)]+=int(a)
    out={x:a for x,a in out.items() if a}
    if strong:
        assert all(a%x.denominator==0 for x,a in out.items())
    for i in range(d+1):
        assert sum(a*x**i for x,a in out.items())==int(i==1)
    print(d,R,H.degree(),M,len(out),max(x.denominator for x in out),
          sum(map(abs,out.values())),flush=True)
    return out


if __name__=='__main__':
    for d in range(2,9):
        make(d)
    for d in (2,3,4):
        make(d,True)
