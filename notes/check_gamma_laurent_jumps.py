from flint import fmpq as Q
from math import gcd
from functools import cache

@cache
def sample(d):
    n=8*d
    h=n.bit_length()-1
    def approx(v):
        s=Q.harmonic(v)-Q(1,2*v)
        for k in range(2,2*d+1,2):
            s+=Q.bernoulli(k)/(k*v**k)
        return s
    center=(1-h)*approx(n)+h*approx(n//2)
    k=2*d+2
    rho=2*h*abs(Q.bernoulli(k))/(k*(n//2)**k)
    den=1<<(8*d)
    assert rho*den<1
    return int((center*den).floor()),den

def best(num,den,M):
    x0,x1,y0,y1=1,0,0,1
    u,v=num,den
    while v:
        k,r=divmod(u,v)
        if x0+k*x1>M:
            break
        x0,x1=x1,x0+k*x1
        y0,y1=y1,y0+k*y1
        u,v=v,r
    assert x1 and abs(num*x1-den*y1)*(M+1)<=den
    assert gcd(x1,y1)==1
    return (x1,y1)

def run(limit):
    R,B=1,8
    misses=[]
    events=[]
    largest=0
    count=0
    prev=None
    for n in range(2,limit+1):
        p=n//gcd(R,n)
        if p==1:
            continue
        R*=p
        count+=1
        d=1<<(n-1).bit_length()
        t,D=sample(d)
        H=B if p==2 else n**3
        minus=best(t*R,D,B)
        plus=best(t*R,D,H)
        if n<=12:
            for cap,res in ((B,minus),(H,plus)):
                assert min((abs(t*R*i-D*((2*t*R*i+D)//(2*D))),i) for i in range(1,cap+1))[1]==res[0]
        if minus[1]%p==0 and plus[1]%p==0:
            misses.append(n)
            if prev and H/B<2.5:
                assert minus==plus
                assert plus[1]==prev[1]*p and plus[0]==prev[0]
        if prev:
            J=p*plus[0]*prev[1]-prev[0]*plus[1]
            if J:
                events.append(n)
                largest=max(largest,abs(J))
        prev=plus
        B=H
    print('prime powers',count,'both divisible',misses,'changes',len(events),'max abs determinant',largest)

if __name__=='__main__':
    run(1024)
