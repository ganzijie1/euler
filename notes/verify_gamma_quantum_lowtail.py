from flint import fmpz_poly as P
from math import factorial as f,comb
x=P([0,1])
def check(N,n):
    J=N-n-1
    d=J-n
    q=P([0]*d+[comb(n,i)*f(J+1)//f(d+i+1) for i in range(n+1)])
    p=P([sum(q[i]*(-1)**(i-r)*f(i-r) for i in range(r,J+1)) for r in range(J+1)])
    Q=x*q.derivative()+q
    R=x*p.derivative()-x*(p-q)
    assert q*R-p*Q==(-1)**(d+1)*f(J+1)*f(n)*x**d
    T=sum((-1)**i*f(i) for i in range(N))
    for u,v in [(q,p),(Q,R)]:
        assert (v(1)-T*u(1))%(f(J+1)*f(n))==0
if __name__=='__main__':
    for N in range(2,52):
        for n in range(0,1+(N-1)//2):
            check(N,n)
    print('passed',sum((i+1)//2 for i in range(2,52)))
