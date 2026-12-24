from math import comb, factorial, gcd, lcm, prod, log, ceil
from sympy import primerange


def test(N,k):
    A=N//7+1+(N//7)%2
    B=N//3
    D=k+5
    J=lcm(*range(1,N+1))
    high=B-2-2*D
    assert N%6==3 and high>=A+2*D
    selected=[set(range(A,B,2*ceil(log(N))))|{B-2} for _ in range(7)]
    g=0
    def add(r,a):
        nonlocal g
        assert A<=a<=high and a%2 and 0<=r<=6
        selected[r].update(range(a,a+2*D+1,2))
        d=(-1,1,1,-2,1,1,-1)[r]*prod(j-r for j in range(7) if j!=r)
        z,rem=divmod(J*d*(-6)**D*factorial(D),
                     prod(3*a+r+6*i for i in range(D+1)))
        assert rem==0
        g=gcd(g,z)
        return z
    for r in range(7):
        add(r,A)
    for p in primerange(2,N+1):
        P=p
        while p*P<=N:
            P*=p
        x=N//P*P
        a=min(B-2,A+2*((x-3*A)//6))
        r=x-3*a
        z=add(r,a if a<=high else a-2*D)
        if p>5:
            assert z%p
    common=list(primerange(N//100+1,N//50+1))[:D+3]
    assert len(common)==D+3
    for p in common:
        for r in range(7):
            a=A+2*((-(3*A+r)*pow(6,-1,p))%p)
            assert add(r,a)%p
    assert 720%g==0
    initial=g
    def F(n):
        return sum(J//j for j in range(1,n+1))-J//(2*n)
    for p in (2,3,5):
        x=p
        while x*p<=N:
            x*=p
        while 2*x<=N:
            x*=2
        b=(x+2)//3
        b+=1-b%2
        assert A<=b-2*D
        z=sum((-1)**i*comb(D,i)*(F(3*(b-2*i))-F(b-2*i)) for i in range(D+1))
        assert z%p
        g=gcd(g,z)
    assert g==1
    for r,S in enumerate(selected):
        ss=sorted(S)
        for t in range(0,len(ss)-D-1,17):
            block=ss[t:t+D+2]
            V=prod(j-i for i in block for j in block if j>i)
            v=[V//prod(i-j for j in block if i!=j) for i in block]
            assert all(sum(u*n**h for u,n in zip(v,block))==0 for h in range(D+1))
    print(N,k,initial,g,len(set.union(*selected)),(B-A)//2)


if __name__=='__main__':
    for n in (12003,24003,36003):
        test(n,2)
