from flint import fmpz_mat
from math import gcd

def check(q):
    n=q//2+1
    ps=[p for p in range(2,q+1) if q%p==0 and all(p%i for i in range(2,p))]
    rows=[[1]+[0]*(n-1)]
    def vec(p,a):
        z=[0]*n
        def add(k,v):
            i=k%q
            z[min(i,q-i)]+=v
        add(a*p,-p)
        for i in range(p):add(a+i*(q//p),1)
        return z
    for p in ps:
        v=vec(p,0)
        for a in range(1,q//p//2+1):
            rows.append([x-y for x,y in zip(vec(p,a),v)])
    A=fmpz_mat(rows)
    phi=sum(gcd(q,i)==1 for i in range(q))
    assert n-A.rank()==phi//2-1+len(ps)
    return [int(x) for x in A.snf().entries() if x>1]

if __name__=='__main__':
    for q in range(3,161):
        z=check(q)
        if q<=40 or q in (60,72,90,105,120,144,150,160):print(q,z)

