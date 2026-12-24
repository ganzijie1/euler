"""Exact certificate for two log kernels. No evaluation of Euler's constant."""
from flint import fmpq as Q, fmpq_poly as Poly
from math import factorial
from functools import lru_cache

def rounded(x,N):
    return Q((2*x.p*2**N+x.q)//(2*x.q),2**N)

@lru_cache(None)
def weights(K):
    h=K-1
    N=4*K
    f=Poly([1])
    for j in range(h):
        f*=Poly([-j,1])
    w=[]
    for i in range(h):
        b=f//Poly([-i,1])
        w.append(rounded(b.integral()(1)/b(i),N))
    # Bound |D^(h)|/h! using s+1+1/(s-1).
    err=Q((h+1)*factorial(h)*5*K,(K-1)**(h+1))+Q(6*K*h,2**N)
    return w,err

def test(K,d,c):
    N=4*K
    assert N&(N-1)==0 and 2*d<=K
    w,err=weights(K)
    x=Poly([-1,2])
    a,b=Poly([1]),x
    u,v=Q(1),c
    def tri(i):
        return max(0,d-abs(i))
    f=Poly([0])
    for j in range(2*d-1):
        f+=a*(u*(1 if j==0 else 2)*sum(tri(i)*tri(i-j) for i in range(1-d,d)))
        a,b=b,2*x*b-a
        u,v=v,2*c*v-u
    p=[Q(0)]*(N+1)
    q=p.copy()
    jumps=[Q(0)]*K
    for j in range(1,2*d):
        p[j]=rounded(f[j-1],N)
        if j==1:
            continue
        z=-p[j]*Q(j-1,j*j)
        level=K.bit_length()-1
        k=j
        while k<K:
            k*=2
            level-=1
        for i in range(K):
            jumps[i]+=z*(level+int(K+i<k))
    loss=err*sum(map(abs,jumps))+Q(2*d,2**N)
    loss=Q((loss.p*2**N+loss.q-1)//loss.q,2**N)
    p[1]+=2*loss
    for i,z in enumerate(jumps,K):
        p[i]-=z*Q(i*i,i-1)
        p[i+1]+=z*Q((i+1)**2,i)
    h=Poly(jumps)*Poly(w)
    for r,z in enumerate(h.coeffs(),K):
        p[r]-=z*Q(r*(r-2),(r-1)**2)
        q[r]+=z*Q(r*r,r-1)
    logs={}
    a=b=Q(0)
    for j in range(1,N+1):
        a+=p[j]/j**2+q[j]*Q(3-j,j**3)
        y=p[j]*Q(j-1,j**2)+q[j]*Q(j-2,j**3)
        b+=y
        k=j
        while k%2==0:
            logs[2]=logs.get(2,0)+y
            k//=2
        if k>1:
            logs[k]=logs.get(k,0)+y
    assert all(z==0 for z in logs.values())
    bound=-a/b
    print(N,d,'lower' if b>0 else 'upper',float(bound),bound.q.bit_length(),float(loss),flush=True)
    return b,bound

if __name__=='__main__':
    for K,d in [(64,12),(128,24),(256,48),(512,96)]:
        for sign in [-1,1]:
            c=Q(-26424,100000)+sign*Q(14,10*d)
            b,r=test(K,d,c)
            assert sign*b>0
            if K==512:
                assert r>Q(52914,100000) if b>0 else r<Q(62474,100000)
