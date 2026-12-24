from check_gamma_forward_joint import check,E,u,P,Q,prevprime,primerange,power,lcm,rnd
from flint import arb,ctx


def project(k,cut,a):
    X,U,W,V=check(k,cut,a)
    D=X.degree()
    K=2*k
    L=lcm(*range(1,K+1))
    assert U.truncate(k).denom()==1
    B=U.truncate(k)(u)
    # Round the quotient with the highest terms removed to respect support.
    real,rem=divmod(V.truncate(k)(u)*X,u**k)
    assert rem==B
    Z=rnd(real.truncate(D-2*k+2))
    jet=P()
    for c in reversed(Z.coeffs()):
        jet=(jet*(1+E)+c).truncate(k)
    add=[]
    for i in range(k):
        modulus=1
        for p in primerange(2,k+1):
            J=K if p<=cut else (k//p+1)*p
            if k+i<J:
                modulus*=power(p,K+1)//p
        delta=U[i+k]-jet[i]
        add.append(int(delta.numerator)*pow(int(delta.denominator),-1,modulus)%modulus)
    B+=u**k*(Z+P(add)(u))
    assert B.denom()==1 and B.degree()<=D-k+1
    R,rem=divmod(X-W.truncate(k)(u)*B,u**k)
    assert not rem and L%R.denom()==0
    # For each prime cancel the highest denominator powers first.
    pieces={j:P() for j in range(k+1,K+1)}
    for p in primerange(2,K+1):
        m=power(p,K+1)//p
        while m>1:
            j=next(t for t in range(k+1,K+1) if t%m==0)
            b=j-k-1
            assert (m*R).denom()%p
            den=int((m*R).denom())
            residues=P([int((v*den).numerator)*pow(den,-1,p)%p for v in (m*R).coeffs()])
            t,rem=divmod(residues,u**b)
            assert all(int(x)%p==0 for x in rem.coeffs())
            t=P([int(x)%p for x in t.coeffs()])
            pieces[j]+=(-1)**(j-1)*(j//m)*t
            R-=t*u**b/m
            assert ((m//p)*R).denom()%p
            m//=p
    assert R.denom()==1
    pieces[k+1]+=(-1)**k*(k+1)*R
    C={j:P() for j in range(k,K+1)}
    C[k]=B
    for j,t in pieces.items():
        C[j]+=t
        C[j-1]-=t
    assert all(t.denom()==1 and t.degree()+j-1<=D for j,t in C.items())
    assert sum((W.truncate(j)(u)*t for j,t in C.items()),P())==X
    assert sum(C.values(),P())==B and B(1)==1
    size=int(sum(abs(z) for t in C.values() for z in t.coeffs()))
    print('integer verification passed, total weight bits',size.bit_length(),flush=True)
    return C,B.left_shift(a)


if __name__=='__main__':
    for k,a,cut in [(31,3,5),(43,5,7),(59,7,11)]:
        project(k,cut,a)
