from sympy import divisors
from flint import nmod_mat

def matrix(L,t,extra=False):
    def row(s,i):
        r=[0]*L
        for h,w in enumerate([-1,3,-3,1]):
            for j in range(i+h*s+1):
                d=i+h*s-j
                u,v=divmod(j*(L//s),L)
                r[v]+=w*(L//s)*(1 if d==0 else 2)*(10*d*d+1)*t**u*(j*(L//s) if extra else 1)
        return r
    rows=[]
    for b in divisors(L):
        ds=divisors(b)
        if len(ds)<3:
            continue
        s=L//b
        a=ds[1]
        for i in range(s):
            x=row(s,i)
            y=row(a*s,a*i)
            for c in ds[2:]:
                z=row(c*s,c*i)
                rows.append([(c*c-a*a)*v+(1-c*c)*w+(a*a-1)*u for v,w,u in zip(x,y,z)])
    return rows

for L in [12,18,24,30,36,48,60]:
    rows=matrix(L,7)
    m=nmod_mat(rows,1000003)
    aug=nmod_mat(rows+matrix(L,7,True),1000003)
    print(L,m.nrows(),m.rank(),aug.rank(),flush=True)
assert aug.rank()==60
assert m.rank()==59
for t in range(5):
    v=[60-i+i*t for i in range(60)]
    assert all(sum(a*b for a,b in zip(row,v))==0 for row in matrix(60,t))
print("Degree <=4 kernel certificate passed")
