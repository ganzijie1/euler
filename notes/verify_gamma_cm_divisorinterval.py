from math import factorial, isqrt
from flint import fmpq as Q
def bound(L,M,h,B):
    s=2*L+h
    den=sorted(abs(2*i-2*h-1) for i in range(M+1))
    assert len(den)>=2*s+2
    z=Q(factorial(M),4*factorial(2*L-1)**2*6**(2*h)*B**h*isqrt(B))
    for i in range(2*s):
        z*=max(Q(1),Q(2*(i//2)+1,den[i]))
    for a in den[2*s:-2]:
        z*=Q(2,a)
    return z/den[-2]

from verify_gamma_cm_divisorlayers import powers,moments
from flint import fmpq_mat as Mat

def extremum(U):
    m=(len(U)-1)//2
    G=Mat([[U[i+j+2] for i in range(m)] for j in range(m)])
    b=Mat([[U[i+1]] for i in range(m)])
    assert G.det()>0
    return U[0]-(b.transpose()*G.solve(b))[0,0]

def simplest(x,y):
    assert 0<x<y
    a=int(x.p)//int(x.q)
    if y>=a+1:
        return Q(a+1)
    if x==a:
        return Q(a)
    return a+1/simplest(1/(y-a),1/(x-a))

def interval(pair,L,k,h):
    M=4*L+2*h+1
    assert bound(L,M,h,1<<k)<Q(1,4)
    U=moments(pair,L,k,M+2*L)
    hi=extremum(U)/2
    lo=-extremum([y/1296-x for x,y in zip(U,U[1:])])/2
    assert 0<lo<hi<1
    r=simplest(lo,hi)
    assert lo<r<hi
    p,q=int(r.p),int(r.q)
    v=pow(p,-1,q)
    u=(p*v-1)//q
    assert Q(u,v)<lo and hi<Q(p-u,q-v)
    assert p*v-u*q==1
    bits=(1/(hi-lo))
    print(L,h,int(bits.p//bits.q).bit_length()-1,lo.q.bit_length(),hi.q.bit_length(),r.q)
    return lo,hi

if __name__=='__main__':
    pair=powers(32768,128)
    x,y=0,1
    for L,h in [(11,6),(13,7),(15,9),(17,11)]:
        a,b=interval(pair,L,14,h)
        assert x<a<b<y
        x,y=a,b

