"""Check three transported columns and the boundary tail using real balls."""
from flint import arb, ctx
from math import comb, factorial as fac
ctx.prec=2048
def harm(n,p=1):
    return sum((arb(1)/i**p for i in range(1,n+1)),arb(0))
def extra(k,order):
    # Remainder after k=250 is at most 2*251^2/251! for the tested derivatives
    return arb(0,2*arb(251)**2/fac(251))+sum(
        (arb(fac(k))**2*fac(i-k-1)**2*i**order/fac(i)**3 for i in range(k+1,251)),arb(0))
def direct(n):
    out=[[arb(0) for _ in range(3)] for j in range(3)]
    for i in range(n+1):
        w=arb(comb(n,i))**2/fac(i)
        l=2*harm(n-i)-3*harm(i)
        l2=2*harm(n-i,2)+3*harm(i,2)
        b=(1,l,(l*l+l2)/2)
        for j in range(3):
            for t in range(3):
                out[j][t]+=w*sum(comb(j,h)*i**(j-h)*b[t-h] for h in range(min(j,t)+1))
    for j in range(3):
        out[j][2]+=extra(n,j)
    return out
M=direct(0)
assert M[2][2].overlaps(arb(1).exp())
acc=arb(3)
for n in range(81):
    if n:
        A=[[n*n+4*n-3,2*n-3,3],[(3*n-2)*n,(n-2)*n,2*n],[(2*n-1)*n*n,-n*n,n*n]]
        M=[[sum(A[i][j]*M[j][k] for j in range(3))/n**2 for k in range(3)] for i in range(3)]
    if n<=12 or n in (30,50,80):
        R=direct(n)
        for i in range(3):
            for j in range(3):
                assert (M[i][j]-R[i][j]).contains(0)
                assert abs(M[i][j]-R[i][j])<arb("1e-260")
    V=[-row[1]-arb.const_euler()*row[0] for row in M]
    acc+=(8*n+5)*V[0]
    assert (acc-((10*n+5)*V[0]-3*V[1]+4*V[2])).contains(0)
print("3 columns, 16 checkpoints, 81 sums OK")

