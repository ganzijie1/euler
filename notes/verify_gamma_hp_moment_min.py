from flint import arb,arb_mat,ctx
from math import factorial
ctx.prec=7000
e=arb(1).exp()
g=arb.const_euler()
st=[1]
mom=[]
t=1
for k in range(132):
    if k:
        t=k*t+(-1)**k
    mom.append(2*factorial(k)*t-e*t*t)
raw=[]
for k in range(132):
    raw.append(sum(j*x for j,x in zip(st,mom)))
    st=[0]+[i*st[i]+st[i-1] for i in range(1,len(st))]+[1]
a=[sum(c*raw[k+i] for i,c in enumerate([4,-12,13,-6,1]))/4 for k in range(128)]
def solve(d,v):
    z=arb_mat([[v[i+j] for j in range(d-1)] for i in range(d-1)])
    return 1/z.inv()[0,0]
for d in [2,3,4,8,16,32,64]:
    l=-solve(d,a)
    u=solve(d,[y-x for x,y in zip(a,a[1:])])
    assert l<g<u
    if d>2:
        assert l>old_l and u<old_u
    old_l,old_u=l,u
    print(d,l.str(11),u.str(11),(u-l).str(8))
