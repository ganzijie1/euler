from flint import fmpz_mat,arb,ctx,fmpq
from sympy import primerange
from fractions import Fraction


def gram(N):
    primes=list(primerange(2,N+2))
    cols=[]
    for p in primes:
        col=[0]*(N+1)
        t=p
        while t<=N+1:
            for j in range(t-1,N+1,t):
                col[j]+=1
            t*=p
        a=[]
        while col:
            a.append(col[0])
            col=[x-y for x,y in zip(col,col[1:])]
        cols.append(a)
    A=fmpz_mat(cols)
    return A*A.transpose()


def check(N):
    G=gram(N)
    def minor(i,j):
        return fmpz_mat([[G[k,l] for l in range(j,G.nrows())] for k in range(i,G.nrows())]).det()
    a=minor(1,1)
    b=fmpz_mat([[G[k,l] for l in range(1,G.nrows())] for k in [0]+list(range(2,G.nrows()))]).det()
    x=fmpq(-b,a)
    r2=fmpq(8*minor(2,2),a)
    y=arb(3).log()/arb(2).log()
    assert (arb(x)-y)**2<arb(r2)
    z=Fraction(int(x.p),int(x.q)).limit_denominator(1<<(N//4))
    err=abs(x-fmpq(z.numerator,z.denominator))
    print(N,G.nrows(),float(-arb(r2).log()/2),float(-abs(arb(x)-y).log()),int(x.q).bit_length(),
          z,float(-(arb(err)+arb(r2).sqrt()).log()),flush=True)


if __name__=='__main__':
    ctx.prec=2048
    for n in [16,32,64,128,256,512]:
        check(n)
