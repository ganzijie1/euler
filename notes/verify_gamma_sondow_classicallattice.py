from math import lcm,comb,gcd
from fractions import Fraction as Q
from sympy import primerange
from flint import fmpz_mat,fmpq_mat


def coefficients(n,m):
    primes=list(primerange(2,2*m+1))
    D=lcm(*range(1,2*m+1))
    H=[0]
    for i in range(1,2*m+1):
        H.append(H[-1]+D//i)
    rows=[]
    for s in range(n,m+1):
        w=[0]*(2*s+1)
        A=0
        for j in range(s+1):
            b=comb(s,j)**2
            A+=b*H[s+j]
            if j<s:
                w[s+j+1]=w[s+j]+2*b*(H[s-j]-H[j])
        row=[]
        for p in primes:
            power=p
            value=0
            while power<=2*s:
                value+=sum(w[power::power])
                power*=p
            row.append(value)
        rows.append(row+[comb(2*s,s),A])
    return primes,D,rows


def image(n,m,details=False,compare=False):
    primes,D,rows=coefficients(n,m)
    mat=fmpz_mat(rows)
    if details:
        L,T=mat.hnf(transform=True)
        assert T*mat==L
    else:
        L=mat.hnf()
    residual=[i for i in range(L.nrows()) if not any(L[i,j] for j in range(len(primes)))
              and (L[i,len(primes)] or L[i,len(primes)+1])]
    if len(residual)!=2:
        print(n,m,'residual rank',len(residual),flush=True)
        return
    i,j=residual
    C=int(L[i,len(primes)])
    A=Q(int(L[i,len(primes)+1]),D)
    B=Q(int(L[j,len(primes)+1]),D)
    assert not L[j,len(primes)] and C>0 and B>0
    barrier=1
    for p in primes:
        if p*p>2*m:
            barrier*=p**((2*n-1)//(p-1))
    assert C%barrier==0
    ratio=A/B
    if compare:
        local=1
        for k,p in enumerate(primes):
            # Bezout reduction to one nonzero log coefficient.
            small=fmpz_mat([[row[k],row[-2]] for row in rows]).hnf()
            if small[0,0]:
                local=lcm(local,int(small[1,1]))
            else:
                local=lcm(local,int(small[0,1]))
        assert C%local==0
        print(n,m,'joint/single',C//local,flush=True)
    print(n,m,'bits',C.bit_length(),barrier.bit_length(),'A',A.numerator.bit_length(),
          A.denominator.bit_length(),'B',B.numerator.bit_length(),B.denominator.bit_length(),
          'pure C', (C*ratio.denominator).bit_length(),flush=True)
    if details:
        print(C,A,B,flush=True)
    return C,A,B


def certificate(n,m,p,exponent):
    primes,D,rows=coefficients(n,m)
    M=p**exponent
    scales=[gcd(*(row[i] for row in rows)) or 1 for i in range(len(primes))]
    def basis(ids):
        mat=fmpz_mat([[row[i]//scales[i] for i in ids]+[row[-2]] for row in rows])
        L=mat.hnf()
        assert all(L[i,i]!=0 for i in range(len(ids)+1))
        return L
    ids=list(range(len(primes)))
    for k in reversed(range(len(primes))):
        test=[i for i in ids if i!=k]
        if basis(test)[len(test),len(test)]%M==0:
            ids=test
    L=basis(ids)
    l=len(ids)
    A=fmpq_mat([[L[i,j] for j in range(l)] for i in range(l)])
    b=fmpq_mat([[L[i,l]] for i in range(l)])
    x=A.solve(b)
    coeff=[]
    for i in range(l):
        val=Q(int(x[i,0].numerator),int(x[i,0].denominator))
        den=val.denominator
        part=1
        while den%p==0:
            den//=p
            part*=p
        z=val.numerator*pow(den,-1,part*M)%(part*M)
        if 2*z>part*M:
            z-=part*M
        coeff.append(Q(z,part))
    for row in rows:
        val=sum(y*(row[i]//scales[i]) for y,i in zip(coeff,ids))
        assert (val-row[-2])%M==0
    print(n,m,M,[(primes[i],str(y),str(Q(D,scales[i]))) for y,i in zip(coeff,ids)],flush=True)


if __name__=='__main__':
    for n in [4,6,8,10,12,16,20,24,30,40]:
        image(n,3*n,n==10,compare=True)
    for p,e in [(2,2),(3,1)]:
        certificate(10,30,p,e)
