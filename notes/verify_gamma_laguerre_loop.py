from flint import fmpq as R, fmpq_poly as Poly
from math import comb, factorial


def check(n):
    H=[R(0)]
    for i in range(1,n+1):
        H.append(H[-1]+R(1,i))
    x=Poly([0,1])
    q=Poly([R((-1)**i*comb(n,i),factorial(i)) for i in range(n+1)])
    p=Poly([q[i]*(2*H[i]-H[n-i]) for i in range(n+1)])
    def L(f):
        return x*f.derivative().derivative()+(1-x)*f.derivative()+n*f
    assert not L(q)
    assert L(p)==2*q.derivative()-q+(-x)**n/factorial(n)
    W=x*(q*p.derivative()-p*q.derivative())-q*q
    assert W[0]==-1 and W.derivative()-W==q*(-x)**n/factorial(n)
    assert (p[n-1]*q[n]-p[n]*q[n-1])/q[n]**2==n*n+2*n
    if n==8:
        a,b=R(15),R(16)
        assert q(a)*q(b)<0
        print(q(a),q(b),p(a),p(b))


if __name__=="__main__":
    for n in range(1,81):
        check(n)
    print(80)
