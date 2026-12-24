from itertools import combinations_with_replacement
from math import prod,comb,log
from flint import fmpq, fmpq_mat, arb,ctx
from sympy import primerange


def point(j,b,k):
    return [(1-k-i)*harm[2**(i+1)*j]+(k+i)*harm[2**i*j] for i in range(b+1)]


def test(b,d):
    size=comb(b+d,d)
    rows=[]
    for j in range(1,size+1):
        v=point(j,b,2)
        rows.append([prod(v[i] for i in a) for a in combinations_with_replacement(range(b+1),d)])
    assert fmpq_mat(rows).rank()==size
    print(b,d,size)


def test_prime(k):
    m=1<<k
    x,y,z=point(m//2,2,k)
    a=x-(y-x)**2/(z-2*y+x)
    count=0
    for p in primerange(2*int(m**0.5)+2,m//2):
        j=m//(2*p)
        if 4*m>=(8*j+1)*p:
            continue
        for actual,target in zip([x,y,z],point(j,2,k)):
            assert int((actual*p-target).p)%p==0
        count+=1
    print(k,count,round(log(int(a.q))/m,4),float(a_as_ball(a)-arb.const_euler()))


def a_as_ball(t):
    return arb(t.p)/t.q


if __name__=='__main__':
    ctx.prec=256
    harm=[fmpq(0)]
    for i in range(1,16385):
        harm.append(harm[-1]+fmpq(1,i))
    for b in (1,2,3):
        for d in (1,2,3,4):
            test(b,d)
    for k in range(8,13):
        test_prime(k)
