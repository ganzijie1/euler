from fractions import Fraction as F
from verify_gamma_bt_binetmom import coefficients
from sympy import Matrix, primerange


def mul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]+=x*y
    return c


def universal(m):
    b,q=zip(*coefficients(m+10))
    q=[1]+[F(int(i==0)-16*t,2*i+1) for i,t in enumerate(q)]
    q2=mul(q,q)
    q3=mul(q2,q)
    def solve(delta,step,g,rhs):
        a=[F(0)]
        for j in range(1,m+9):
            t=2*j+delta
            correction=(4*(t-1)*g(j-1)-(2*t-5)*g(j-2)*(j>1)-(2*t+1)*g(j))
            a.append(((2*(t-1)**2+16)*a[-1]-(t-3)*(t-2)*(a[-2] if j>1 else 0)
                      +step*correction+rhs(j))/(t*(t+1)))
        return a
    X=solve(-1,1,lambda j:-8*j if j else -1,lambda j:q2[j])
    Y=solve(0,2,lambda j:-4*(2*j+1),lambda j:-q3[j+1])
    A=[0,1,1]
    B=[1,6,1]
    terms=[(b,0,-1,mul(A,A)),(X,1,F(1,2),mul(A,B)),(Y,1,F(-1,16),mul(B,B))]
    def moment(i):
        return sum(f*sum(x*y for x,y in zip(mul([1,-3,3,-1],r),seq[i+k:]))
                   for seq,k,f,r in terms)
    return [moment(i) for i in range(m)]


if __name__=='__main__':
    a=universal(90)
    for r in primerange(17,100):
        s=r//2-7
        row=[x*r*r for x in a[:2*s-1]]
        assert all(x.denominator%r for x in row)
        assert all(x.numerator%r==0 for x in row[:s-1])
        assert (2*row[s-1]+1).numerator%r==0
    print(a[:3])
    for r in primerange(19,59):
        i=(r-19)//2
        assert a[i].denominator%r==0 and a[i].denominator%(r*r)
        assert all(t.denominator%r for t in a[:i])
    b=[x for x,_ in coefficients(180)]
    for p in primerange(23,120):
        h=p//2
        r=[0,1,1]+[0]*(h-2)+[-F(p,4),-F(6*p,4),-F(p,4)]
        r=mul(mul(r,r),[1,-3,3,-1])
        for i in range(min(20,2*((h-2)//2)-7)):
            diff=-sum(x*y for x,y in zip(r,b[i:]))-a[i]
            assert diff.numerator%p==0 and diff.denominator%p
    for d in range(4,12):
        det=Matrix(d-3,d-3,lambda i,j:a[i+j]).det()
        assert det
        print(d,[p for p in primerange(4*d+5,300) if det.p%p==0])
