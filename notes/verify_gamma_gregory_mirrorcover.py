from collections import deque, Counter
from fractions import Fraction as F
from math import gcd


def path(u,r,H,limit,cut):
    q=deque([(1,0,())])
    seen={(1,0,0)}
    den=u.denominator
    while q:
        a,b,steps=q.popleft()
        n=a*u.numerator+b*den
        if not n or len(steps)>=19:
            continue
        h=gcd(a*r+b,H)
        scale=h*den
        bot=cut.numerator*scale
        top=(cut.denominator-cut.numerator)*scale
        div=cut.denominator*abs(n)
        for i in range(bot//div+1,(top-1)//div+1):
            j=i if n>0 else -i
            c=a*i
            d=b*i-(h if n>0 else -h)
            g=gcd(c,d)
            c//=g
            d//=g
            if max(c,abs(d))>limit:
                continue
            key=(c,d,(len(steps)+1)%2)
            if key in seen:
                continue
            more=steps+((a*j,b*j,h),)
            if key==(1,-1,1):
                return more
            seen.add(key)
            q.append((c,d,more))


def certify(P,r,H,cut):
    a,b=1,0
    left,right=F(0),F(1)
    fac=F(1)
    for j,(c,d,h) in enumerate(P):
        assert H%h==0 and (c*r+d)%h==0
        assert a*d==b*c
        fac*=abs(F(c,a*h)*F(c,h))**((-1)**j)
        x,y=sorted(((cut*h-d)/c,((1-cut)*h-d)/c))
        left=max(left,x)
        right=min(right,y)
        a,b=-c,h-d
    assert len(P)%2==1 and a==-b
    return left,right


def cover(cut=F(1,5)):
    stats=Counter()
    bad=[]
    def solve(r,H,x,y):
        while x<y:
            for bound in (20,100,600):
                p=path(x,r,H,bound,cut)
                if p:
                    break
            if not p:
                if H in (120,840,2520):
                    new={120:840,840:14280 if r==99 else 2520,2520:27720}[H]
                    for z in range(r,new,H):
                        solve(z,new,x,y)
                else:
                    bad.append((r,x))
                return
            l,t=certify(p,r,H,cut)
            assert l<x<t
            x=t
            stats[H,len(p)]+=1
    for r in range(1,120,2):
        solve(r,120,F(1,15),F(1,5))
    print(stats,len(bad),bad[:15])
    assert not bad


if __name__=='__main__':
    cover()
