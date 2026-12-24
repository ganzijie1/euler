from math import gcd,isqrt,log,sqrt
from sympy import primerange
from flint import fmpq as Q,fmpz as Z


def coins(K,sample=None):
    first=1<<(K.bit_length()-1)
    powers=[]
    target=Z(first)
    for p in primerange(3,2*K+2):
        q=p
        while q<=2*K+1:
            powers.append((q,p))
            target*=p
            q*=p
    powers.sort()
    def denom(j):
        return j*(2*j-1)*(2*j+1)
    L=Z(denom(first))
    steps=[]
    costs=[Q(0) for _ in range(4)]
    for stage in (1,2,3):
        for q,p in powers:
            if L%q==0:
                continue
            if stage==1:
                if q**5>K and not(p==3 and q**3<=K):
                    continue
                j=q*(1<<((K//q).bit_length()-1))
            elif stage==2:
                if q>isqrt(K):
                    continue
                if p==3:
                    j=(q-1)//2
                else:
                    n=q+{1:-1,5:3,7:2,11:6}[q%12]
                    j=n*(n-5)//12
                    assert 2*j-1==(n-6)*(n+1)//6
                    assert 2*j+1==(n-2)*(n-3)//6
            else:
                j=(q-1)//2
            d=denom(j)
            assert 2<=j<=K and d%q==0
            common=gcd(int(L%d),d)
            r=d//common
            costs[stage]+=Q(r-1,d)
            steps.append((j,d,r))
            L*=r
    assert L==target
    total=sum(costs)
    def represent(y):
        assert y>=total and (y*L).denominator==1
        left=L
        rem=(y*left).numerator
        value=Q(0)
        used=0
        height=0
        for j,d,r in reversed(steps):
            unit=left//d
            c=(int(rem%r)*pow(int(unit%r),-1,r))%r
            rem-=c*unit
            assert rem%r==0 and rem>=0
            rem//=r
            left//=r
            value+=Q(c,d)
            used+=int(c>0)
            height+=c
        assert left==denom(first)
        assert value+Q(rem,left)==y
        return used+int(rem>0),int(height+rem)
    represent(total+Q(1,L))
    if sample:
        m,a=sample
        def f(n):
            return n*Q.harmonic(n)-Q(1,2)
        U=2*(f(m+1)-f(m))-f(m*m)+2*f(m*(m+1))-f((m+1)**2)
        y=a-m*U
        assert Q(10508303,10**7)<m*y<Q(10508304,10**7)
        print("sample",m,a,"scaled gap",float(m*y),"ratio",float(y/total))
        print("nonzero, mass",represent(y))
    print(K,len(steps),[round(float(x),8) for x in costs[1:]],round(float(total)*sqrt(K)*log(K),5))


if __name__=='__main__':
    for K in (512,1024,4096,16384):
        coins(K)
    coins(247**2,(246,142))
