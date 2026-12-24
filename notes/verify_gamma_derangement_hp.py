from flint import fmpq as R, fmpq_mat
from math import factorial as fac, prod, lcm


def row(a,m,s):
    p,q=[],[]
    prev=0
    for i in range(m+1):
        slope=intercept=R(0)
        for j in range(i+1):
            t=j-a
            v=R(prod(t-l for l in range(m+1,3*m+s)),
                fac(m)*prod(t-l for l in range(i+1,m+1))*fac(j)**2*fac(i-j)**2)
            w=v*(sum(R(1,t-l) for l in range(m+1,3*m+s))
                 -sum(R(1,t-l) for l in range(i+1,m+1))
                 -2*sum(R(1,j-l) for l in range(i+1) if l!=j))
            slope+=w
            intercept+=v+(t-i)*w
        p.append((-1)**i*(intercept-prev+2*a*slope))
        q.append((-1)**i*slope)
        prev=slope
    def f(k):
        return R((-1)**(k-1)*fac(k-1)*fac(a)**2,fac(a+k)**2) if k>0 else R(0)
    def coeff(k):
        return sum((p[i]+(k-i)*q[i])*f(k-i) for i in range(m+1))
    b=[-coeff(k) for k in range(m+1)]
    assert all(coeff(k)==0 for k in range(m+1,3*m+s))
    assert coeff(3*m+s)
    L=lcm(*range(1,3*m+3),*range(a+1,a+3*m+3))
    for v in (p,q,b):
        assert all((t*fac(i)*L**8).q==1 for i,t in enumerate(v))
    return [sum(b),sum(p),sum(q)]


if __name__=="__main__":
    for a in (1,2,5,9,24,64,999):
        for m in range(1,16):
            assert fmpq_mat([row(a,m,s) for s in range(3)]).det()
    print(105)
