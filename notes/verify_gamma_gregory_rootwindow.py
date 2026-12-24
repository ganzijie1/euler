from flint import fmpq as Q, fmpq_mat as R
from sympy import primerange, factorint
from math import lcm


def run(n,d,logs):
    inv=[Q(1)]
    for k in range(1,n+d):
        inv.append(-sum(inv[k-i]/(i+1) for i in range(1,k+1)))
    columns=[]
    for m in range(1,n+1):
        columns.append(inv[n+1:n+d])
        inv=[Q(1)]+[inv[i]-inv[i-1] for i in range(1,n+d)]
    rows=list(map(list,zip(*columns)))
    if logs:
        for p in primerange(2,n+1):
            rows.append([factorint(m).get(p,0) for m in range(1,n+1)])
    rr,rank=R(rows).rref()
    pivots=[next(j for j in range(n) if rr[i,j]) for i in range(rank)]
    count=0
    for j in range(n):
        if j in pivots:
            continue
        v=[Q(int(i==j)) for i in range(n)]
        for i,col in enumerate(pivots):
            v[col]=-rr[i,j]
        scale=lcm(*(int(x.q) for x in v))
        v=[int(x*scale) for x in v]
        assert all(sum(x*y for x,y in zip(row,v))==0 for row in rows)
        mass=sum(v)
        assert mass%lcm(*range(1,d+1))==0
        for p in primerange(2,d+1):
            power=p
            while power<=d:
                for r in range(power):
                    assert (sum(v[r::power])-mass//power)%p**(n//power)==0
                    count+=1
                power*=p
            if logs and p*p>n:
                assert mass%p**(1+n//p)==0
    return count


if __name__=='__main__':
    print(sum(run(n,d,logs) for n in (12,24,36,48,64)
              for d in (2,3,5,8,9,11) for logs in (False,True)))
