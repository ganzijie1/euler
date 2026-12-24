from check_gamma_forward_unit import E,P,Q,u,power
from sympy import primerange,prevprime,factorint
from math import gcd


def test(k):
    T=int(prevprime(k+1))**2
    g=0
    Jmax=2*k
    V=P([1])
    W=P([Q((-1)**i,i+1) for i in range(Jmax)])
    for i in range(1,Jmax):
        V-=P([(W*V)[i]]).left_shift(i)
    for p in [int(prevprime(2*k+4)),*primerange(2,k+1)]:
        if p>k:
            J=k
            X=E
            nxt=True
        else:
            N=power(p,k+1)//p
            J=(k//N+1)*N
            q=power(p,J+1)//p
            assert J%q==0 and (p-1)*q>=J
            X=P()
            for i,w in enumerate(W.truncate(J)(u).coeffs(),1):
                for b in range((i-1)%q+1,T+1,q):
                    factors=factorint(b)
                    if all(q*t<=T for t in factors):
                        break
                else:
                    return False
                X+=w*(E**b-sum(m*(E**(q*t)-E**q) for t,m in factors.items()))
            assert not (X-E*W.truncate(J)(u))%(E**q-1)
            nxt=False
        B=E*(V*X.right_shift(1)(E+1)).truncate(J)(u)
        y=J if nxt else J-1
        Z,err=divmod((y+1)*(X-W.truncate(J)(u)*B),(-u)**y)
        assert not err
        assert max(B.degree()+J-1,Z.degree()+y)<=T
        assert B(1)==1
        assert B.denom()%p and Z.denom()%p
        g=gcd(g,int(B.denom()*Z.denom()))
    return g==1


if __name__=='__main__':
    results=[k for k in range(6,33) if test(k)]
    print(results)
