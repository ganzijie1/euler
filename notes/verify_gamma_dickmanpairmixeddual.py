from flint import fmpq as Q, arb, ctx
from math import factorial
def check(N):
    F=factorial(N)
    ctx.prec=5*F.bit_length()+160
    G=-arb(-1).ei()
    X=G*arb(1).exp()
    W=X
    T=0
    J=1
    B=Q(0)
    S=Q(0)
    for i in range(1,N+1):
        T+=(-1)**(i-1)*factorial(i-1)
        J=i*J+(-1)**i
        W+=(-1)**i*(X-T)/factorial(i)
        B+=Q(1,i)
        if i<N:
            B+=Q((-1)**(i+1)*factorial(N-i),i*F)
            S+=Q((-1)**(i+1),i*factorial(i))
    assert (Q(J*T,F)-S+B).q==1
    assert (W-J*(X-T)/F).unique_fmpz() is not None
    assert abs(W-B+arb.const_euler())<arb(1)/(N*F)
    z=(-1)**(N+1)*(F*arb(-1).exp()-J)
    assert 0<z<arb(1)/(N+1)
    for k,j in [(1,0),(N,F//2),(F+1,-17)]:
        l=k*J+(-1)**N*j
        A=k*G-Q(l*T,F)
        delta=(-1)**N*(X-T)/F
        A-=k*W+j*delta+(-1)**(N+1)*(k*z+j)*X/F
        assert A.unique_fmpz() is not None
if __name__=='__main__':
    for N in range(1,101):
        check(N)
    print(100)
