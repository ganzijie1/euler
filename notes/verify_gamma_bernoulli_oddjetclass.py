from flint import fmpz_mat
from math import comb,factorial,prod
from sympy import factorint


def b(k):
    h=k+k%2
    f=factorial(h-1)
    return h+(f&-f).bit_length()-1


def test(d,N):
    A=N//7+1+N//7%2
    ll=list(range(A,N+1,2))
    def lift(l):
        j=0
        while l<A:
            l*=3
            j+=1
        return [comb(l//2,r)-j*(comb(3*A//2,r)-comb(A//2,r)) for r in range(1,d+1)]
    rows=[]
    for l in ll:
        v=lift(l)
        for p,e in factorint(l).items():
            v=[i-e*(j-h) for i,j,h in zip(v,lift(p),lift(1))]
        rows.append(v)
    mat=fmpz_mat(rows).hnf()
    idx=prod(int(mat[j,j]) for j in range(d))
    assert idx==1<<(b(d+1)-1)
    Q=1<<b(d+1)
    powers=[prod(pow(2*i+1,(-1)**(j-i)*comb(j,i),Q)
                  for i in range(j+1))%Q for j in range(1,d+1)]
    assert all(prod(pow(p,e,Q) for p,e in zip(powers,v))%Q==1 for v in rows)
    print(d,N,idx)


if __name__=='__main__':
    for d in range(1,17):
        test(d,max(201,(2*d+1)**2))
