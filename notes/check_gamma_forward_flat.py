from math import comb,lcm
from sympy import prevprime
from flint import arb,ctx
from check_gamma_forward_integer import project
from check_gamma_forward_unit import P,Q,E,u
from check_gamma_forward_projection import correction

def test(k=31,cut=5,a=3,m=8):
    C,B=project(k,cut,a)
    W=P([Q((-1)**i,i+1) for i in range(2*k)])
    D=int(prevprime(k+1))**2-k
    H=[Q(0)]
    for i in range(1,D+m+1):
        H.append(H[-1]+Q(1,i))
    def harmonic(B,s):
        return sum(c*H[n+s-1] for n,c in enumerate(B.coeffs()) if c)
    def joined():
        return sum((W.truncate(j)(u)*x for j,x in C.items()),P()).left_shift(a)
    X=joined()
    A=harmonic(B,0)
    ctx.prec=5*D+2048
    L=lcm(*range(1,2*k+1))
    unit=L//(k+1)
    logs=[arb(i+1).log() for i in range(X.degree()+m)]
    for r in range(1,m+1):
        N=lcm(*range(1,D+r+1))
        I=arb.const_euler()-arb(harmonic(B,r))+sum(arb(x)*logs[i+r-1] for i,x in enumerate(X.coeffs()) if x)
        j=int((I*N/unit).floor().unique_fmpz())
        if r%2==0:
            j+=1
        R=correction(k+r,a+r,D+r,Q(-j,N))
        Z=P()
        for n,c in enumerate(R.right_shift(r).coeffs()):
            if c:
                for i in range(r+1):
                    v=(-1)**(r+i)*comb(n+r-1,r-i)*comb(k+r-1,i)
                    Z+=(c*v*(1-E)**(r-i)).left_shift(n+i)
        C[k]+=L*Z.right_shift(a)*W.truncate(k+1)(u)
        C[k+1]-=L*Z.right_shift(a)*W.truncate(k)(u)
        Y=sum(C.values(),P()).left_shift(a)
        for s in range(r):
            assert harmonic(B,s)==harmonic(Y,s)
        assert harmonic(Y,r)-harmonic(B,r)==Q(j*unit,N)
        assert 0<(-1)**(r+1)*(I-arb(Q(j*unit,N)))<arb(Q(unit,N))
        B=Y
    assert X==joined() and A==harmonic(B,0)
    assert all(p.denom()==1 for p in C.values())
    print('shifts',m,'error below 2^',-(lcm(*range(1,D+2))//unit).bit_length()+1,'original unchanged')

if __name__=='__main__':
    test()
