from math import comb, lcm, exp
from fractions import Fraction as Q

def make(a,b,n):
    # Choose target normalized Bernstein coefficients
    w=[0.0]+[exp(1-n/j)*n/j for j in range(1,n+1)]
    w[-2]=1.0
    # U=bW+alpha(t-1)+(1-alpha)(-(1-t)^n+(t^n-W)/n)
    h=sum((1-w[j])/(n-j) for j in range(n))
    g=(1+sum(1/i for i in range(1,n+1))-h)/n
    alpha=(a-b*h-g)/(1-g)
    targets=[(b-(1-alpha)/n)*w[j]+alpha*(j/n-1) for j in range(n)]
    # particular integer solution
    e=-b
    z=6*(1-Q(e,2)-a)
    def C(j,k):
        return comb(j,k) if 0<=k<=j else 0
    base=[b*C(n,j)-C(n-1,j)+e*C(n-2,j)+int(z)*C(n-3,j-1) for j in range(n+1)]
    s=Q()
    prev=0
    out=[base[0]]
    for j in range(1,n-1):
        scale=(n-j)*comb(n,j)
        s+=(Q(targets[j])*comb(n,j)-base[j])/scale
        k=round(s*scale/(j+1)) if j<n-2 else 0
        out.append(base[j]+(j+1)*k-(n-j)*prev)
        prev=k
    return out+base[-2:]

def verify(a,b,c):
    n=len(c)-1
    assert c[-1]==b and n*b-c[-2]==1 and c[0]==-1
    assert sum((Q(b)-Q(c[j],comb(n,j)))/(n-j) for j in range(n))==a
    t=[0,0]+c+[0]
    v=[(j-1)*t[j+1]-(n+2-j)*t[j]-t[j+2] for j in range(n+2)]
    return min(Q(x,comb(n+1,j)) for j,x in enumerate(v))

if __name__=='__main__':
    for a,b in [(1,1),(2,3),(3,5),(7,12),(11,19),(-1,-2),(-4,-7)]:
        for n in [16,32,64,128,256,512,1024,2048]:
            v=verify(a,b,make(a,b,n))
            if v>0:break
        print(a,b,n,float(v),flush=True)
