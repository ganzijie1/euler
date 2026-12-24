from math import comb,lcm
from sympy import primerange

def test(n,a,b):
    d=lcm(*range(1,2*n+2))
    assert b>=2*(a+n)
    w=[]
    for j in range(n+1):
        vals=[(-1)**j*comb(4*a*x*(x+1)+a+j-1,j) for x in range(2*j+1)]
        t=0
        for i in range(2*j+1):
            t+=(-1)**i*vals[0]*(d//(i+1))
            vals=[y-x for x,y in zip(vals,vals[1:])]
        w.append(t)
    W=[sum((-1)**(j-i)*comb(j,i)*w[j] for j in range(i,n+1)) for i in range(n+1)]
    assert sum(W)==d
    for p in primerange(3,n+2):
        powers=[p]
        while powers[-1]*p<=b:
            powers.append(powers[-1]*p)
        m=powers[-1]
        if m>n+1: continue
        e=1+(n+1-m)//(m-m//p)
        t=sum(x*sum(i%q==0 for q in powers) for i,x in enumerate(W,a))
        assert (t-2*sum(d//q for q in powers))%p**e==0 and t%p
        yield (n,a,b,p,len(powers),e)

if __name__=='__main__':
    out=[r for n in (8,12,18,24,33,45,60,80,121) for a in (1,4,8) for b in (2*(a+n),3*(n+1)+16,6*(n+1)) for r in test(n,a,b)]
    print(len(out),max(out,key=lambda r:r[-1]),max(out,key=lambda r:r[-2]))
