"""Check the Jacobi construction over Q, including both variables."""
from fractions import Fraction as Q
from math import comb,prod,gcd,lcm
from sympy import primerange
from flint import arb,ctx


def internal(h,k,shifts,total):
    (m1,_),(m2,_),(M,w3) = sorted(shifts)
    b=h+2
    n=M+k-1
    if k-b+1 <= M+b:
        return
    K=w3*(M-m1)*(M-m2)
    ds=[j*comb(M+j-1,j) for j in range(b,k+1)]
    levels=[ds[0]]
    for val in ds[1:]:
        levels.append(lcm(levels[-1],val))
    D=levels[-1]
    assert D==lcm(*range(1,n+1))
    modulus=D//ds[0]
    while gcd(modulus,K)>1:
        modulus//=gcd(modulus,K)
    def moment(j):
        return sum(Q(w,j*comb(r+j-1,j)) for r,w in shifts)
    adjusted=total-32*(n+1)**4*moment(h)
    assert (adjusted*D).denominator==1
    z=int(adjusted*D)*pow(K,-1,modulus)%modulus
    for idx in range(len(ds)-1,0,-1):
        j=b+idx
        ratio=levels[idx]//levels[idx-1]
        coef=z*pow(levels[idx]//ds[idx],-1,ratio)%ratio
        assert coef<=n+1
        z-=coef*(levels[idx]//ds[idx])
        assert z%ratio==0
        z//=ratio
        val=(j-1)*(j-2)*moment(j-2)-(j-1)*(2*j-3+m1+m2)*moment(j-1)+(j-1+m1)*(j-1+m2)*moment(j)
        assert val==Q(K,ds[idx])
        adjusted-=coef*val
    assert D//modulus%adjusted.denominator==0
    print('internal bits', total.denominator.bit_length(),adjusted.denominator.bit_length(),ds[0].bit_length())
    sequence=[(m1,j) for j in range(b,k+1)]
    sequence.extend((M,j) for j in range(m1+k-M+1,k+1))
    ds=[j*comb(r+j-1,j) for r,j in sequence]
    levels=[ds[0]]
    for val in ds[1:]:
        levels.append(lcm(levels[-1],val))
        assert levels[-1]//levels[-2]<=n+1
    assert levels[-1]==D
    adjusted=total-64*(n+1)**4*moment(h)
    z=int(adjusted*D)
    for idx in range(len(ds)-1,0,-1):
        r,j=sequence[idx]
        other=[s for s,w in shifts if s!=r]
        a,c=other
        weight=dict(shifts)[r]*(a-r)*(c-r)
        ratio=levels[idx]//levels[idx-1]
        coef=z*pow(levels[idx]//ds[idx],-1,ratio)%ratio
        z-=coef*(levels[idx]//ds[idx])
        assert z%ratio==0
        z//=ratio
        val=(j-1)*(j-2)*moment(j-2)-(j-1)*(2*j-3+a+c)*moment(j-1)+(j-1+a)*(j-1+c)*moment(j)
        assert val==Q(weight,ds[idx])
        adjusted-=coef*val/weight
    assert adjusted==Q(z,ds[0])
    print('combined normalized denominator bits',adjusted.denominator.bit_length())


def run(h,n,i,j,a,b,c,d):
    m = 2**i*3**j
    k = h+2*n
    w1,w2 = d*i+c*j,a*i+b*j
    assert a*c-b*d == 1 and i>=b and j>=d
    shifts = [(m,1+w1+w2),(m*3**a//2**b,-w1),(m*2**c//3**d,-w2)]
    assert all(r>=m for r,w in shifts)
    assert prod(r**w for r,w in shifts if w>0)==prod(r**(-w) for r,w in shifts if w<0)
    den = comb(n+m-1,n)
    J = [Q((-1)**(n-l)*comb(n,l)*comb(n+m-1+l,l),den) for l in range(n+1)]
    assert sum(J)==1
    P = [Q(0)]*(k+1)
    for l,x in enumerate(J):
        for r,y in enumerate(J):
            P[h+l+r]+=x*y
    def beta(x,y):
        return Q(1,x*comb(x+y-1,x))
    assert sum(P[l]*beta(l-h+1,m) for l in range(h,k+1))==Q(1,(2*n+m)*den**2)
    C = [Q(1)]
    for l in range(1,k+1):
        C.append(-sum(C[l-r]/(r+1) for r in range(1,l+1)))
    B = prod(p**((h-1)//(p-1)) for p in primerange(2,h+1))
    T = [Q(0)]*(k+1)
    rows = [[Q(0)]*(l+1) for l in range(k+1)]
    for l in range(h,k+1):
        rows[l][0]=B*P[l]*(1+Q(64*k**4,l))
        for r in range(1,l+1):
            rows[l][r]=B*P[l]*C[l-r]
    for l in range(h,k+1):
        tail = sum(P[l+1:])
        T[l]=rows[l][0]+B*(tail*C[l]-int(l==h))
    for l in range(h+1,k+1):
        tail=sum(P[l:])
        for r in range(2,l+1):
            z=B*C[l-r]*tail/r
            rows[l-1][r-1]+=r*z
            rows[l][r]-=r*z
            rows[l-1][0]-=z
            rows[l][1]+=z
    for l in range(h,k+1):
        rows[l][0]-=T[l]
    assert rows[h]==[B]+[B*C[h-r] for r in range(1,h+1)]
    assert not any(any(row) for l,row in enumerate(rows) if l!=h)
    E=4*k**3
    diag=[Q(0)]*(k+1)
    diag[:h]=[B*x for x in C[:h]]
    diag[h]=B+E
    for l in range(h,k+1):
        diag[l]+=round(T[l])
    ctx.prec=8*(max(r for r,w in shifts)+k)
    error=B*arb.const_euler()
    total=Q(0)
    for r,w in shifts:
        rat=B*sum(Q(1,l) for l in range(1,r))-sum(diag[l]*beta(l,r) for l in range(1,k+1))
        error-=w*arb(rat.numerator)/rat.denominator
        total+=w*rat
    upper=(1+w1+w2)*(Q(96*k**4*B,m*(2*n+m)*den**2)+2*E*beta(h,m))
    assert error>0 and error<arb(upper.numerator)/upper.denominator
    N=max(r for r,w in shifts)+k-1
    powers=[sum(diag[l]*(-1)**j*comb(l,j) for l in range(j,k+1)) for j in range(k+1)]
    primes=list(primerange(N//2+1,N+1))
    for p in primes:
        residue=sum(w*sum(powers[max(0,p-r+1):]) for r,w in shifts)
        assert (p*total).denominator%p!=0
        assert (p*total-residue).numerator%p==0
    print(h,n,shifts,error.str(7),float(upper),N,total.denominator.bit_length(),
          [p for p in primes if total.denominator%p])
    internal(h,k,shifts,total)


if __name__=="__main__":
    for h,n,i,j in [(4,6,2,1),(8,14,3,2),(12,22,4,2),(16,44,5,2)]:
        run(h,n,i,j,1,1,2,1)
    run(12,80,3,2,1,1,2,1)
    run(20,136,4,2,1,1,2,1)
