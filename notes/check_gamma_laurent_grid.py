from check_gamma_laurent_optimal import clear,construct,Q,comb
from math import factorial,prod,gcd,lcm
from sympy import primerange

def enclosure(d):
    h=(16*d*d).bit_length()
    n=2**h
    def bound(v):
        t=Q.harmonic(v)-Q(1,2*v)
        for j in range(2,8*d+1,2):
            t+=Q.bernoulli(j)/(j*v**j)
        return t
    center=(1-h)*bound(n)+h*bound(n//2)
    k=8*d+2
    radius=2*h*abs(Q.bernoulli(k))/(k*(n//2)**k)
    return center,radius

def evaluate(q,N):
    total=1
    w=[0]*(16*N+1)
    for i in range(1,len(w)):
        w[i]=total
        total-=q.get(i,0)
    assert total==0
    def part(a,b):
        if b-a<40:
            return sum(Q(w[i],i) for i in range(a,b))
        h=(a+b)//2
        return part(a,h)+part(h,b)
    return part(1,len(w))

def nearest(y):
    return int((y+Q(1,2)).floor())

def project(d,N):
    q=construct(N,d,1,clear(N,d))
    A=evaluate(q,N)
    old=A
    center,radius=enclosure(d)
    R=1
    m=2
    while lcm(R,m)<=d**(3*d):
        R=lcm(R,m)
        m+=1
    depth=(16*N-1)//(m-1)
    def trial(h):
        n=nearest(center*(R*h))
        return abs(center*(R*h)-n),h,n
    dist,h,n=min(trial(h) for h in range(1,depth+1))
    denom=R*h
    assert radius*denom<dist<=Q(1,depth+1)
    goal=Q(n,denom)
    def Y(k,x,steps=None):
        nonlocal A
        cols=[(-1)**(k-j)*comb(k,j)*(x+j)**d for j in range(k+1)]
        g=Q.harmonic(2*x)-Q.harmonic(x)
        value=Q(0)
        for j,c in enumerate(cols):
            value+=c*g
            g+=Q(1,2*(x+j)+1)-Q(1,2*(x+j)+2)
        if steps is None:
            steps=nearest((goal-A)/value)
        else:
            r=steps
            t=(goal-A)/value
            steps=int(t.numerator)*pow(int(t.denominator),-1,r)%r
        A+=steps*value
        for j,c in enumerate(cols):
            q[2*(x+j)]=q.get(2*(x+j),0)+c*steps
            q[x+j]=q.get(x+j,0)-c*steps
    for k in (2*d+1,3*d+1,4*d+1):
        Y(k,N)
    D=3*d
    odd=factorial(D)
    r=odd & -odd
    P=1<<((16*N-1).bit_length()-1)
    Y(4*d+1,P//2-4*d,r*P)
    t=prod(range(2*N+1,2*N+2*D+2,2))//(odd//r)
    # Each t is odd. Only the factors gained by the running lcm need storage.
    data=[]
    L=1
    for x in range(N,8*N-D):
        g=gcd(L,t)
        data.append((t,t//g))
        L*=t//g
        t=t*(2*x+2*D+3)//(2*x+1)
    gap=(goal-A)*L/r
    assert gap.denominator==1
    gap=int(gap)
    for i in reversed(range(len(data))):
        x=N+i
        t,b=data[i]
        if not i:
            z=gap
        else:
            z=gap*pow(L//t,-1,b)%b
            z-=b*int(2*z>b)
        gap=(gap-z*(L//t))//b
        L//=b
        if z:
            for j in range(D+1):
                h=x+j
                y=z*(-1)**j*comb(D,j)*(h*(h+1)//2)**d
                for k,v in [(2*h+2,y),(h+1,-y),(2*h,-y),(h,y)]:
                    q[k]=q.get(k,0)+v
    assert not gap and L==1 and evaluate(q,N)==goal
    assert sum(q.values())==1 and min(q)>=N and max(q)<=16*N
    for j in range(1,d+1):
        assert not sum(y*x**j for x,y in q.items())
        assert not sum(Q(y,x**j) for x,y in q.items())
    for p in primerange(2,16*N+1):
        e=p
        val=0
        while e<=16*N:
            val+=sum(q.get(j,0) for j in range(e,16*N+1,e))
            e*=p
        assert not val
    low=(abs(center-goal)-radius)*int(goal.denominator)
    high=(abs(center-goal)+radius)*int(goal.denominator)
    assert 0<low<high<1
    print(d,N,int(old.denominator).bit_length(),goal,float(low),float(high),sum(abs(z) for z in q.values()).bit_length(),denom,n,float(dist+radius*denom),flush=True)

if __name__=='__main__':
    for d in (2,4,6,8):
        project(d,max(32,d**4))
