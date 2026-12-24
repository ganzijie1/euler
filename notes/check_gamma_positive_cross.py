from flint import fmpq as F, fmpq_mat
from math import factorial
from itertools import combinations
from random import Random

q,p,x=[1,2],[0,1],[F(1),F(5,4)]
for n in range(1,201):
    for w in q,p,x:
        w.append(2*(n+1)*w[n]-n*n*w[n-1])
    x[-1]+=F(1,(n+2)**2)


def check(indices):
    a,b,c,d=indices
    f=factorial(a)**2
    rows=[]
    for i in indices:
        t=x[i]/q[i]
        u,v=divmod(q[i]*p[a+1]-p[i]*q[a+1],f)
        assert v==0
        w,v=divmod(q[a]*p[i]-p[a]*q[i],f)
        assert v==0
        rows.append([u*t.q,w*t.q,u*t.p,w*t.p])
    det=fmpq_mat(rows).det()
    assert det and det.q==1
    assert det.p%((factorial(b)//factorial(a))**2)==0
    return det>0


r=Random(517)
cases=list(combinations(range(5,22),4))
cases.extend(sorted(r.sample(range(10,200),4)) for j in range(400))
print(len(cases),sum(map(check,cases)))
