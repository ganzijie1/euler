from flint import arb,ctx
from math import log,lcm
from verify_gamma_prevost_lift import exp_rational,Fraction

def solve(N):
    u=(3*N+3)//4
    D=lcm(*range(u+1,N+1))
    ctx.prec=7*N+128
    scale=1<<(3*N)
    threshold=(arb(33)*N/25).exp()
    def index(n):
        i,j=0,7*n//10
        def test(m):
            return arb(n+m)**(n+m)/(arb(n-m)**(n-m)*arb(m)**(2*m))>=threshold
        assert test(j)
        while j>i+1:
            k=(i+j)//2
            if test(k):j=k
            else:i=k
        assert test(j) and test(j+1)
        return j
    def form(n,m):
        r=(-1)**n
        total=arb(0)
        for j in range(n+1):
            total+=r*arb(m+j+1).log()
            r=-r*(n-j)*(n+j+1)//(j+1)**2
        return int((total*scale).floor().unique_fmpz())
    m=index(u)
    a,b,c=form(u,m),form(u,m+1),form(u+1,index(u+1))
    assert a!=b
    # Two integral basis vectors scaled by the same denominator.
    def vector(s,t):
        z3=(u+1)*t*(a-b)
        z1=-b*s*D-(c-b)*(u+1)*t
        z2=s*D*(a-b)-z1-z3
        assert z1*a+z2*b+z3*c==0
        return z1,z2,z3
    def dot(x,y):return sum(z*w for z,w in zip(x,y))
    x,y=vector(1,0),vector(0,1)
    while True:
        if dot(x,x)>dot(y,y):x,y=y,x
        k=(2*dot(x,y)+dot(x,x))//(2*dot(x,x))
        if k==0:break
        y=tuple(j-k*i for i,j in zip(x,y))
    lo,hi=exp_rational(Fraction(313,1000))
    d=abs((a-b)*D)
    ok=Fraction(dot(y,y),d*d)<lo**(2*N)
    assert ok or Fraction(dot(y,y),d*d)>hi**(2*N)
    print(N,m,[round((log(dot(z,z))/2-log(d))/N,6) for z in (x,y)],ok,flush=True)
if __name__=='__main__':
    for N in (128,256,384,512,768,1024,1280,1536,1792,2048,2560):solve(N)
