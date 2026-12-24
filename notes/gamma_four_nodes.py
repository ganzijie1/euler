"""Exact four-node representation with a first-order zero."""
from fractions import Fraction as Q
from math import prod

X = (2,6,12,20)
base = (0,-1,2,0)
down = (-1,5,-4,0)
up = (90530440,-1745944200,4888643760,-3233230000)


def weights(p,q):
    assert q>0
    a = ((13860*p-7996*q)*pow(13860*59637,-1,53))%53
    b = (7996*q+13860*(59637*a-p))//53
    if b<0:
        step = 13860*59637
        k = (-b+step-1)//step
        a += 53*k
        b += step*k
    assert a>=0 and b>=0
    return [q*x+b*y+a*z for x,y,z in zip(base,down,up)]


def check():
    H = [Q(0)]
    for i in range(1,21):
        H.append(H[-1]+Q(1,i))
    R = [2*H[i]-H[x] for i,x in enumerate(X,1)]
    def evaluate(v):
        return sum(r*w for r,w in zip(R,v))
    assert evaluate(base)==Q(1999,3465)
    assert evaluate(down)==Q(-53,13860)
    assert evaluate(up)==59637
    for t in range(4):
        def numerator(v):
            return sum(w*prod(t+y for y in X if y!=x) for x,w in zip(X,v))
        assert numerator(base)==t*(t+2)*(t+20)
        assert numerator(down)==20*t*(t+20)
        assert numerator(up)==3*5431826400*t*t
    for p in range(-100,101):
        for q in range(1,41):
            w = weights(p,q)
            assert sum(w)==q and evaluate(w)==p
            assert sum(Q(v,x) for v,x in zip(w,X))==0


if __name__=="__main__":
    check()
