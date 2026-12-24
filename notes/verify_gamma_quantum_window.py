from verify_gamma_quantum_path import *
from math import log
def window(n,r,mask):
    A=Mat(3,3,[1,0,0,0,1,0,0,0,1])
    rows=A.tolist()
    for inc in mask:
        d=(r+1)**(2*inc)
        A=A*Mat(3,3,pol[inc](n,r))
        rows=[[v*d for v in row] for row in rows]+A.transpose().tolist()
        n+=1
        r+=inc
    G=Mat(rows)
    augmented=Mat([[int(i==t) for t in range(len(rows))]+[n**6*x for x in row] for i,row in enumerate(rows)])
    R=Mat([row[:-3] for row in augmented.lll().tolist() if not any(row[-3:])])
    assert R.nrows()==3*len(mask)
    assert (R*G).is_zero()
    return R
if __name__=='__main__':
    from sympy import diag,Matrix,limit
    D=diag(1,1,j)
    inv=(D.inv()*step(1).inv()*D).applyfunc(cancel)
    # Leading homogeneous terms before taking h/j -> 1.
    def lead(e):
        z,v=e.as_numer_denom()
        from sympy import Poly
        deg=Poly(v,j,h).total_degree()
        assert Poly(z,j,h).total_degree()<=deg
        assert v.subs(h,j).expand().coeff(j,deg)!=0
        return limit(e.subs(h,j),j,PyInfinity)
    from sympy import oo as PyInfinity
    assert inv.applyfunc(lead)==Matrix([[4,0,0],[3,4,-2],[2,0,0]])
    pol=[coefficient(i) for i in range(2)]
    for k in [1,2,3,4,6,10]:
        for n in (100000319,1000000000000000033):
            r=int(n*(1-log(4)/log(n)))
            R=window(n,r,[1]*k)
            Q=Mat(3,3,[1,0,0,0,1,0,0,0,1])
            den=1
            for i in range(k):
                Q=Q*Mat(3,3,pol[1](n+i,r+i))
                den*=(r+i+1)**2
            def minor(delete):
                return abs(Mat([row for a,row in enumerate(R.transpose().tolist()) if a not in delete]).det())
            last=minor([3*k,3*k+1,3*k+2])
            assert last*den**3==minor([0,1,2])*abs(Q.det())
            assert minor([0,3*k,3*k+1])==last*den*abs(Q.inv()[2,0])
            print(k,n,[round(log(max(abs(x) for x in row))/log(n),2) for row in R.tolist()])

