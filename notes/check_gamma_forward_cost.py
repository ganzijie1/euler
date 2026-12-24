from check_gamma_forward_integer import project
from check_gamma_forward_projection import correction
from check_gamma_forward_unit import P,Q,u,E
from sympy import primerange,prevprime
from math import lcm
from flint import arb,ctx


def harmonic(B):
    A,H=Q(0),Q(0)
    for i in range(1,B.degree()+1):
        A+=H*B[i]
        H+=Q(1,i)
    return A


def verify(k,cut,a):
    C,B=project(k,cut,a)
    T=int(prevprime(k+1))**2
    m=2*k-1
    D=T-k
    L=lcm(*range(1,2*k+1))
    R=lcm(*range(1,D+1))
    W=P([Q((-1)**i,i+1) for i in range(2*k)])
    A=harmonic(B)
    ideal=sum((W.truncate(j)(u)*p for j,p in C.items()),P())
    ctx.prec=T*3
    goal=Q(int((R*arb.const_euler()).floor().unique_fmpz()),R)
    steps=int(((A-goal)*R*(k+1)/L+Q(1,2)).floor())
    t=correction(k,a,D,Q(steps,R))*L
    C[k]+=t.right_shift(a)*W.truncate(k+1)(u)
    C[k+1]-=t.right_shift(a)*W.truncate(k)(u)
    gap=goal-A+Q(steps*L,R*(k+1))
    Z=correction(m,a,D,gap).right_shift(a)
    C[k]+=Z*u**m
    # Write 1/L as a sum of integer multiples of 1/j.
    alpha={}
    for p in primerange(2,2*k+1):
        q=p
        while p*q<=2*k:
            q*=p
        j=2*k//q*q
        alpha[j]=alpha.get(j,0)+(j//q)*pow(L//q,-1,q)
    delta=sum(x*(L//j) for j,x in alpha.items())-1
    assert delta%L==0
    alpha[2*k]=alpha.get(2*k,0)-2*k*(delta//L)
    for j,x in alpha.items():
        poly=(-1)**j*x*Z*u**(m-j+1)*L*W.truncate(k)(u)
        C[j]+=poly
        C[j-1]-=poly
    assert all(p.denom()==1 and p.degree()+a+j-1<=T for j,p in C.items())
    assert sum((W.truncate(j)(u)*p for j,p in C.items()),P())==ideal
    assert harmonic(sum(C.values(),P()).left_shift(a))==goal
    size=int(sum(abs(z) for p in C.values() for z in p.coeffs()))
    print("projection checked",k,size.bit_length(),int(goal.denominator).bit_length(),flush=True)


if __name__=='__main__':
    for k,a,cut in [(31,3,5),(43,5,7),(59,7,11)]:
        verify(k,cut,a)
