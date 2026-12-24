"""Exact Bernoulli rounding and prime products in overlapping intervals."""
from math import gcd,lcm,prod,log
from flint import fmpq as Q,arb,ctx
from sympy import primerange


def test(limit):
    ctx.prec=3*limit
    coeff=[Q.bernoulli(2*j)/(2*j) for j in range(1,limit//3+1)]
    L=4
    prev=1
    last=None
    stats=[]
    jumps=[]
    for p in primerange(101,limit):
        for m in range(prev+1,p+1):
            L=lcm(L//4,m)*4
        prev=p
        b=p.bit_length()-1
        n=1<<b
        s=p//3
        I=(1-b)*(sum(L//j for j in range(1,n+1))-L//(2*n))
        I+=b*(sum(L//j for j in range(1,n//2+1))-L//n)
        a=0
        for j in range(1,s+1):
            c=coeff[j-1]*L
            assert c.q==1
            a=(a<<(2*b))+int(c)*(1+b*((1<<(2*j))-1))
        Y=I+((a+(1<<(2*b*s-1)))>>(2*b*s))
        assert abs(arb.const_euler()*L-Y)<arb(51)/100
        D=prod(primerange(p-p//10+1,p+1))
        F=D//gcd(D,Y)
        if last:
            d,y,l,f=last
            jump=Y-(L//l)*y
            assert 100*abs(jump)<=51*(1+L//l)
            if jump:
                assert (jump*F*f)%gcd(D,d)==0
            jumps.append((prev_p,p,jump))
        prev_p=p
        last=D,Y,L,F
        stats.append((log(F)/log(D),p))
    print(len(stats),sum(t==1 for t,p in stats),min(stats))
    print("zero jumps",[(a,b) for a,b,j in jumps if not j])
    print("first differences",jumps[:5])
    for x in [125,250,500,1000]:
        block=[j for a,b,j in jumps if x<=a<2*x]
        print(x,len(block),sum(j!=0 for j in block))


if __name__=='__main__':
    test(2000)
