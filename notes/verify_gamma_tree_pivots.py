from verify_gamma_tree_index import rows, lcm, factorial, fmpz_mat, factorint
from sympy import primerange

def pivots(N):
    data=list(rows(1,N))
    D=factorial(N)*lcm(*range(1,N+1))
    size=len(data[0])-1
    M=fmpz_mat([[0]*(size-1)+[D]]+[r[:-1] for r in data])
    basis=[]
    for k in range(N+1):
        B=fmpz_mat(basis+[M.tolist()[k]])
        H=B.hnf()
        h=H.rank()
        if k and h==len(basis):
            V=B.transpose().nullspace()[0]
            from math import gcd
            v=[abs(int(V[j,0])) for j in range(h+1)]
            yield k,v[-1]//gcd(*v)
        basis=H.tolist()[:h]

def check(N):
    from flint import nmod_mat
    table=dict(pivots(N))
    count=0
    for p in primerange(3,N):
        columns=list(primerange(2,p))
        span=[]
        for k in range(1,min(p,N-p+1)):
            if p+k not in table:
                continue
            low,high=factorint(k),factorint(p+k)
            row=[1]+[high.get(j,0)-low.get(j,0) for j in columns]
            if nmod_mat(span+[row],p).rank()>len(span):
                span.append(row)
                expected=2 if k==1 else 1
            else:
                expected=0
            d=table[p+k]
            assert d%p**expected==0 and d%p**(expected+1)!=0,(p,k,d,expected)
            count+=1
    return count

if __name__=='__main__':
    print(check(90))
