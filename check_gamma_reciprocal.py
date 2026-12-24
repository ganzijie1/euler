from flint import fmpq, fmpq_poly, arb, ctx
from check_gamma_manyprimes import val


def harmonic(m):
    return fmpq.harmonic(m-1)


def verify(p,k,j):
    X=fmpq_poly([0,1])
    b=j-k+fmpq(1,p-1)
    W=1+b*(X-1)
    for i in range(1,k+1):
        r=p**(2*i)
        W=W*(r-X)*(r*X-1)/((r-1)**2)
    assert W(1)==1 and W.derivative()(1)==b+k
    for i in range(1,k+1):
        assert W(p**(2*i))==W(fmpq(1,p**(2*i)))==0
    c=fmpq(p-1,p)
    H=[harmonic(p**(j-i)) for i in range(2*k+3)]
    A=sum(w*(H[i]-H[i+1]/p) for i,w in enumerate(W.coeffs()))/c
    D=2*k+2
    h=j-2*k-1
    v=val(A.p,p)-val(A.q,p)
    target=k*(k+1)+h*D-val(D,p)
    assert p**(2*h)>D+2 and v>=target
    exact=D%(p-1)==0 and b.p%p!=0
    if exact:
        assert v==target
    pred=(p**(D-1)-1)*fmpq.bernoulli(D)*W(p**D)/(D*c*p**(j*D))
    ratio=(arb(A)-arb.const_euler())/arb(pred)
    assert ratio>0
    print(p,k,j,v,target,exact,float(ratio),float(arb(A.q).log()/p**j))


if __name__=='__main__':
    ctx.prec=200
    for args in [(5,1,4),(5,1,5),(5,1,6),(5,2,7),(5,3,8),(7,2,6),(7,2,7)]:
        verify(*args)
