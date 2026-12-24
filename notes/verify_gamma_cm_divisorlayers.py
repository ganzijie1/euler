from math import comb, factorial, isqrt
from flint import fmpq as Q, arb, ctx
from verify_gamma_cm_divisorlinear import H

def powers(T, size):
    counts=[0]*T
    for a in range(1,T):
        for b in range(a,T,a):
            counts[b]+=1
    W=[0]*size
    for n in range(1,T):
        if n==T//2:
            half=W.copy()
        u=counts[n]
        for r in range(size):
            W[r]+=u
            u*=n
    return half,W

def moment(W,T,d,l,j):
    p=d-2*l
    return Q(sum((-1)**i*comb(p,i)*T**(p-i)*comb(2*l-1+i,2*j)**2*
                 W[2*l-1+i-2*j] for i in range(p+1)),T**d)

def moments(pair,L,k,D):
    C=2*L*comb(D,2*L)
    U=[C*factorial(2*j)**2*sum(a*moment(W,T,D,L,j)
       for W,T,a in zip(pair,[1<<k,2<<k],[k+1,-k])) for j in range(L)]
    U[0]+=H(D)-H(2*L-1)
    return U

def upper(U):
    L=len(U)
    m=(L-1)//2
    R=1<<(L**L-1).bit_length()
    co=[1]+[0]*m
    for j in range(1,m+1):
        a=1/((2*arb.pi())**4*j**2)
        for t in range(j,0,-1):
            co[t]-=a*co[t-1]
    grid=[R*factorial(2*j)**2 for j in range(m+1)]
    g=[Q(1)]+[Q(int((x*r+Q(1,2)).floor().unique_fmpz()),r)
              for x,r in zip(co[1:],grid[1:])]
    return sum(a*b*U[i+j] for i,a in enumerate(g) for j,b in enumerate(g))/2

def v2(n):
    return (n&-n).bit_length()-1

def show(z):
    error=arb(z)-arb.const_euler()
    assert error>0
    return (z.q.bit_length(),round(float(-error.log()/arb(2).log()),1),
            round(float((error*z.q).log()/arb(2).log()),1))

def test(pair,L,k,h):
    ctx.prec=2048
    T=2<<k
    assert ((isqrt(T)+1)//2)%2
    D=6*L+4*h
    l=(L+1)//2+2
    j=l-1
    d0=6*l+4*h
    d1=8*L
    W=upper(moments(pair,L,k,D))
    Z=W
    def e(d):
        return d*(k+1)-2*v2(comb(d-1,2*j))
    evens=0
    for d in range(d1,d0-1,-1):
        Y=moment(pair[1],T,d,l,j)
        assert Y>0 and Y.q==1<<e(d),(L,d,Y>0)
        evens+=int(e(d)<d*(k+1))
        r=Z*(1<<e(d))
        assert r.q%2,(L,d,v2(int(Z.q)),e(d))
        mod=1<<(e(d)-e(d-1)) if d>d0 else 2
        b=((0 if d>d0 else 1)-int(r.p)*pow(int(r.q),-1,mod))*pow(int(Y.p),-1,mod)%mod
        Z+=b*Y
    assert v2(int(Z.q))==e(d0)
    assert (int(Z.q)>>e(d0))==(int(W.q)>>v2(int(W.q)))
    print(L,k,h,evens,show(W),show(Z),flush=True)

if __name__=='__main__':
    pair=powers(32768,160)
    for L in [11,13,15,17]:
        test(pair,L,14,2)
