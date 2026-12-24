from math import lcm, factorial, gcd, log
from fractions import Fraction as F


def check(x):
    n=4*x
    d=lcm(*range(1,n+1))
    g=max(1,int(x/log(n)/4))
    nodes=sorted({0,x,n,*range(0,n,g)})
    w=F(1)
    a=b=h=F(0)
    weights={}
    for j in range(n+1):
        if j:
            w*=F(x**3,j**3)
            h+=F(1,j)
        a+=w
        b+=h*w
        if j in nodes:
            weights[j]=w
    target=round(d*b/a)
    u=factorial(n)
    u//=u&-u
    goal=(target*a-d*b)*u**3
    last=weights[n]*u**3
    assert goal.denominator==last.denominator==1
    assert gcd(last.numerator,u)==1
    c={j:0 for j in nodes}
    c[n]=goal.numerator*pow(last.numerator,-1,u**3)%u**3
    c[0]=(goal.numerator-last.numerator*c[n])//u**3
    def move(r,s):
        t=weights[s]/weights[r]
        k=round(F(c[r],t.numerator))
        c[r]-=k*t.numerator
        c[s]+=k*t.denominator
    for r,s in zip(nodes,nodes[1:]):
        if r>=x:
            break
        move(r,s)
    for r,s in zip(nodes[:0:-1],nodes[-2::-1]):
        if r<=x:
            break
        move(r,s)
    assert sum(c[j]*weights[j] for j in nodes)==target*a-d*b
    top=max(map(abs,c.values()))
    assert top<=(n+1)*n**(3*g)
    print(x,g,len(nodes),d.bit_length(),top.bit_length(),flush=True)


if __name__=="__main__":
    for k in range(3,10):
        check(2**k)
