"""Test the amplified congruences and exact second moment denominator."""
from fractions import Fraction as Q
from math import comb, lcm
from check_gamma_period_log_explift import powers


def mod(x,q):
    return x.numerator*pow(x.denominator,-1,q)%q


def check(m,k,b):
    h=[Q(0)]
    t=[Q(0)]
    for i in range(1,2*m+k+1):
        t.append(t[-1]+h[-1]/i)
        h.append(h[-1]+Q(1,i))
    def series(j,i):
        return (-1)**i*comb(j,i)*h[j]-sum(
            Q((-1)**(i-a)*comb(j,i-a),a) for a in range(1,i+1))
    target=[b*series(m,k-r) for r in range(1,k+1)]
    crt={}
    for p,q in powers(m):
        if q<k:
            cols=[(j,1) for j in range(m//2-k,m-k+1)]
        else:
            r=max(m//q,2)
            cols=[(s-i,2 if p==2 and s==2*q else 1)
                  for s in ((r-1)*q,r*q) for i in range(1,k+1)]
        mat=[[mod(Q(e*q,r*comb(j+r,r)),q) for j,e in cols]
             +[mod(q*target[r-1],q)] for r in range(1,k+1)]
        mat.append([mod(e*q*q*sum((-1)**i*comb(k,i)*t[j+i]
                                   for i in range(k+1)),q)
                    for j,e in cols]+[mod(-q*q*b*t[m],q)])
        for i in range(k+1):
            l=next(l for l in range(i,len(cols)) if mat[i][l]%p)
            cols[l],cols[i]=cols[i],cols[l]
            for row in mat:
                row[l],row[i]=row[i],row[l]
            inv=pow(mat[i][i],-1,q)
            mat[i]=[x*inv%q for x in mat[i]]
            for a in range(k+1):
                if a!=i:
                    mat[a]=[(x-mat[a][i]*y)%q for x,y in zip(mat[a],mat[i])]
        for (j,e),row in zip(cols,mat):
            crt.setdefault(j,[]).append((e*q,e*row[-1]))
    u=[0]*(2*m+k+1)
    u[m]=b
    for j,conditions in crt.items():
        L=lcm(*range(j+1,j+k+1))
        c=sum((L//q)*pow(L//q,-1,q)*r for q,r in conditions)%L
        for i in range(k+1):
            u[j+i]+=c*(-1)**i*comb(k,i)
    for i in range(k):
        assert sum(x*series(j,i) for j,x in enumerate(u) if x).denominator==1
        assert sum(x*comb(j,i) for j,x in enumerate(u))==b*comb(m,i)
    assert lcm(*range(1,4*m+1))%sum(x*y for x,y in zip(u,t)).denominator==0


if __name__=='__main__':
    for m in [30,49,64,80,100,125,128,160,200,243,256,300]:
        for k in [max(1,m//25),m//8]:
            for b in [1,-1234]:
                check(m,k,b)
        print(m,'verified',flush=True)
