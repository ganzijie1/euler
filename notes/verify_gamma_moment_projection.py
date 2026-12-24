from math import factorial as fac, comb
from flint import fmpq as R, fmpq_mat as Mat


def gram(n):
    m=[1]+[fac(k-1)+2*fac(2*k+1)-2*fac(2*k-1) for k in range(1,n+1)]
    w=[sum(R(comb(4,j)*fac(2*k+j),2**(2*k+j+1)) for j in range(5))
       for k in range(2*n+1)]
    return Mat([[w[i+j]/(m[i]*m[j]) for j in range(n+1)] for i in range(n+1)])


def check(n):
    G=gram(n)
    B=Mat([[1]+[0]*n,[-2]+[-1]*n])
    U=G.solve(B.transpose())
    H=(B*U).inv()
    for b,a in [(1,1),(7,4),(12,7)]:
        y=Mat([[b],[a]])
        x=U*H*y
        assert B*x==y
        z=Mat([[b],[-2*b-a]]+[[0]]*(n-1))
        assert (z-x).transpose()*G*x==Mat(1,1)
        assert (y.transpose()*H*y)[0,0]==(x.transpose()*G*x)[0,0]
    print(n,*(round(int(r.p)/int(r.q),8) for r in
             (1/(B*U)[0,0],-H[0,1]/H[1,1],H[1,1])),flush=True)


if __name__=='__main__':
    for n in [1,2,4,8,16,32,64,96]:
        check(n)
