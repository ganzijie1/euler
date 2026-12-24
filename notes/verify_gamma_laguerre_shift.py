from flint import fmpz_poly as Poly, fmpz_mat
from math import comb,factorial,lcm,gcd

def check(k,r,a=None):
    if a is None: a=k
    widths=[a+1,k+1,k+1,k+1]*r
    offsets=[sum(widths[:i]) for i in range(4*r+1)]
    N=a+2*k+3
    L=(offsets[-1]+N-1)//(r+1)
    d=lcm(*range(1,N+k+1))
    q=[factorial(i)*comb(N,i)**2 for i in range(N+1)]
    Y=[Poly([d]),Poly([d*v for v in q]),Poly([d*i*v for i,v in enumerate(q)]),Poly([d*v//(i-N) for i,v in enumerate(q[:-1])])]
    z=Poly([0,1])
    Z=z**N*(q[-1]*d)
    data=[]
    for t in range(r+1):
        for n in range(N if t==r else 0,L):
            row=[0]*offsets[-1]
            if t<r:
                for i in range(4):
                    for j in range(min(n+1,widths[4*t+i])):
                        row[offsets[4*t+i]+j]=int(Y[i][n-j])
            if t and n>=N:
                row[offsets[4*t-1]+n-N]=q[-1]*d
            data.append(row)
    ker,null=fmpz_mat(data).nullspace()
    assert null
    active=[a for a in range(null) if any(ker[i,a] for i in range(offsets[-2],offsets[-1]))]
    v=[int(ker[i,active[0]]) for i in range(ker.nrows())]
    g=gcd(*v)
    p=[Poly([x//g for x in v[i:j]]) for i,j in zip(offsets,offsets[1:])]
    assert p[-1] and all(p[-1][i]==0 for i in range(L-N))
    rows=[]
    J=r*(3*k+a)+4*r*(4*r-1)//2-(r+1)*L+N+4*r-1
    for step in range(J+1):
        rows.append([x(-1) for x in p])
        if len(rows)>=4*r and fmpz_mat(rows).rank()==4*r: break
        new=[]
        for t in range(r):
            _,b,c,h=p[4*t:4*t+4]
            f=sum(p[4*t+i]*Y[i] for i in range(4))
            if t: f+=p[4*t-1]*Z
            assert all(f[i]==0 for i in range(L))
            for i,w in enumerate([0,-N*N*z*c+z*h,z*b+(2*N*z+1)*c,N*z*h]):
                j=4*t+i
                new.append(p[j].derivative()*z*z+w+((t+1)*z*p[j+4] if t+1<r else 0))
        p=new
    assert fmpz_mat(rows).rank()==4*r
    print(k,r,a,L,null,len(active),len(rows),flush=True)
if __name__=='__main__':
    for r in (2,3):
        for k in (5,7,9,11,13):
            check(k,r)
    for k in [6,9,12]:
        for a in [2,4,2*k,3*k]:
            check(k,2,a)
