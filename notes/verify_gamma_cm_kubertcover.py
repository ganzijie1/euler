from fractions import Fraction as Q
from sympy import divisors
from math import lcm
def cover(n):
    # store pivot columns by largest slot; constants processed last in elimination
    ds=[d for d in divisors(n) if d>1]
    order=sorted((Q(j,d-1),d,j) for d in ds for j in range(d//3+1))
    h=n//2
    old={}
    history=[]
    def reduce(row):
        comb=[]
        while row:
            i=max(row)
            if i not in old: break
            col,k=old[i]
            v=row[i]
            comb.append((k,v))
            for t,u in col.items():
                row[t]=row.get(t,0)-u*v
                if not row[t]:del row[t]
        return comb
    test={i:Q(1) for i in range(h+1)}
    basis={}
    for alpha,d,j in order:
        row={min(i,n-i):Q(1) for i in range(j,n,d)}
        comb=reduce(row)
        if not row:continue
        i=max(row)
        z=row[i]
        old[i]=({t:u/z for t,u in row.items()},(d,j))
        basis[d,j]=z,comb
        if i==max(test):
            history+=reduce(test)
            if not test:
                sol={}
                for t,v in history:sol[t]=sol.get(t,0)+v
                for t,(z,c) in reversed(basis.items()):
                    if t not in sol:continue
                    v=sol[t]/z
                    sol[t]=v
                    for s,w in c:sol[s]=sol.get(s,0)-w*v
                sol={t:v for t,v in sol.items() if v}
                assert all(sum(v for (d,j),v in sol.items() if min(i%d,d-i%d)==j)==1 for i in range(n))
                print(n,alpha,len(sol),lcm(*(x.denominator for x in sol.values())),flush=True)
                return sol
if __name__=='__main__':
    for n in (30,60,120,180,210,420,840,1260,1680,2520):
        cover(n)
