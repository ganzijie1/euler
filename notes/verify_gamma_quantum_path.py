"""Pure integer certificates of bounded digit sums on the staircase."""
from flint import fmpz_mat as Mat, fmpq, fmpz
from sympy import lambdify
from verify_gamma_quantum_stair import step,full,j,h,cancel
from sys import argv
from math import isqrt


def coefficient(delta):
    m=step(delta)
    return lambdify((j,h),[cancel(e*(h+1)**(2*delta)) for e in m],modules='math')


def asint(a):
    assert all(x.q==1 for x in a.entries())
    return Mat(a.nrows(),a.ncols(),[x.p for x in a.entries()])


def div(a,d):
    assert all(x%d==0 for x in a.entries())
    return Mat(a.nrows(),a.ncols(),[x//d for x in a.entries()])


def col(*a):
    return Mat(3,1,list(a))


def generate(limit, tilted=False):
    pol=[coefficient(i) for i in range(2)]
    H=asint(full(1,0))
    r=0
    M=1
    C=fmpq(2)
    T=0
    fac=1
    ratio=fmpq(1)
    for i in range(1,limit+1):
        if i>1:
            T+=-(2*i-2)**2*fac
            fac*=(2*i-1)*(2*i-2)
        new=ratio*(i+1)**2
        shift=max(0,isqrt(4*(i+1))-8) if tilted else 0
        weight=1<<shift
        if tilted=='critical':
            m=i+1
            # floor(sqrt(2m)/log 2) to within one bit, using a lower bound for log 2.
            count=m.bit_length()
            log2=sum(fmpq(2,(2*k+1)*3**(2*k+1)) for k in range(count))
            shift=isqrt(int(2*m/(log2*log2)))
            weight=1<<max(0,shift-6)
        dlt=int(new>=weight*(i+r+1)*(i+r+2))
        ratio=new/(i+r+1) if not dlt else new/((i+r+1)*(i+r+2))
        assert weight<=ratio<weight*(i+r+2+dlt)
        d=(r+1)**(2*dlt)
        P=Mat(3,3,pol[dlt](i,r))
        yield i,r,H,M,C,T,P,d
        H=div(H*P,d)
        M=M*(i+1)**2//(r+1)**dlt
        r+=dlt
        C+=fmpq(2,i+1)+(fmpq(1,r) if dlt else 0)


def near(a,b):
    return (2*a+b)//(2*b)


def choose(data,end,N,K,power=5):
    _,_,H,M,C,T,_,_=data
    def gram(M,i):
        if power=='grid':
            R=M*Mat(3,3,[i,0,0,0,i*i,0,0,0,i*i])
            return R*R.transpose()
        return (M*M.transpose())*i**(2*power)
    G=gram(H,N)+gram(end,K)
    det=G.det()
    metric=asint(G.inv()*det)
    def dot(x,y):
        return (x.transpose()*metric*y)[0,0]
    a=col(M,0,0)
    assert (C*M).q==1
    b=col(-(C*M).p,0,M)
    y=col(-T,1,0)
    while True:
        if dot(b,b)<dot(a,a):
            a,b=b,a
        if 2*abs(dot(a,b))<=dot(a,a):
            break
        b-=a*near(dot(a,b),dot(a,a))
    aa,ab,bb=dot(a,a),dot(a,b),dot(b,b)
    y-=b*near(dot(y,b)*aa-dot(y,a)*ab,aa*bb-ab**2)
    y-=a*near(dot(y,a),aa)
    return y,metric*y,det,dot(y,y)


def certificate(path,N,K):
    root=path[N]
    H=path[K][2]
    y,m,den,cost=choose(root,H,N,K)
    if cost>den*500**2:
        print('endpoint bound exceeded',N,K,'log2 cost^2',cost.bit_length()-den.bit_length(),flush=True)
        return
    z=(H.transpose()*m)*K**10
    ds=path[K-1][-1]
    v=col(*(ds*near(x,ds*den) for x in z.entries()))
    assert max(abs(a) for a in v.entries())<=1000*K**5
    digits={K:v}
    largest=float(max(abs(a) for a in v.entries()))/(K**5)
    for i in range(K-1,N-1,-1):
        _,_,matrix,_,_,_,P,d=path[i]
        old=div(P*v,d)
        z=P*z
        den*=d
        if i>N:
            ds=path[i-1][-1]
            v=col(*(ds*near(x,ds*den) for x in z.entries()))
        else:
            v=asint(matrix.inv()*y)
        coeff=v-old
        digits[i]=coeff
        assert max(abs(a) for a in coeff.entries())<=1000*i**5
        largest=max(largest,float(max(abs(a) for a in coeff.entries()))/(i**5))
    total=col(0,0,0)
    r=root[2]
    for i in range(N,K+1):
        total+=r*digits[i]
        P,d=path[i][-2:]
        r=div(r*P,d)
    assert total==y and total[1,0]==1
    print('passed',N,K,'largest ratio',float(largest),flush=True)


if __name__=='__main__':
    tilted='--tilted' in argv
    if tilted:
        argv.remove('--tilted')
    if '--critical' in argv:
        tilted='critical'
        argv.remove('--critical')
    pairs=[tuple(map(int,a.split(','))) for a in argv[1:]] or [(6,32),(10,80),(12,200),(16,700),(20,2600),(24,4800),(28,8600)]
    keep={x for pair in pairs for x in pair}
    path={r[0]:r if r[0] in keep else (r[0],r[1],None,None,None,None,*r[-2:]) for r in generate(max(keep),tilted)}
    for n,k in pairs:
        certificate(path,n,k)
