from collections import Counter
from math import prod
from random import Random

Q={1:-27,2:108,3:-36,4:-135,6:90,8:54,9:-15,12:-54,18:18,27:-2}

def val(a,p):
    n=0
    while a%p==0:
        a//=p
        n+=1
    return n

def squares(J,target):
    w=Counter()
    a=1
    while a<J:
        b=1
        while a*b<J:
            b*=3
        assert target%(a*a)==0
        digit=(target//(a*a))%4
        w[a*b]+=digit
        target-=digit*(a*b)**2
        a*=2
    assert target%(a*a)==0
    carry=target//(a*a)
    s=1 if carry>=0 else -1
    carry=abs(carry)
    while carry:
        carry,digit=divmod(carry,4)
        w[a]+=s*digit
        a*=2
    return w

def decompose(J,target):
    w=Counter({a:36*b for a,b in squares(J,target).items()})
    for p in [2,3]:
        z=sum(a*a*b*val(a,p) for a,b in w.items())
        assert z%(p*p)==0
        for a,b in squares(J,z//(p*p)).items():
            w[a]+=p*p*b
            w[a*p]-=b
    out=Counter()
    for a,b in w.items():
        out[a]+=b
        for m,c in Q.items():
            out[m*a]-=b*c
    out={a:b for a,b in out.items() if b}
    assert min(out)>=J
    assert all(a==prod(p**val(a,p) for p in [2,3]) for a in out)
    assert sum((60*a*a+6)*b for a,b in out.items())==2160*target
    for p in [2,3]:
        assert sum((60*a*a+6)*b*val(a,p) for a,b in out.items())==0
    return max(map(abs,out.values())),max(out),len(out)

rng=Random(1)
for J in (16,100,10000,10**8,10**12):
    trials=[decompose(J,rng.randint(1,J**3)) for _ in range(30)]
    print(J,*map(max,zip(*trials)))
