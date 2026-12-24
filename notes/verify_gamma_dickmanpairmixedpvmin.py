from flint import arb,ctx,fmpz_mat as Z,fmpq_mat as Q,fmpq
from math import factorial as f
from itertools import product
Qhalf=fmpq(1,2)

def check(n):
    d=f(n)
    ctx.prec=3*d.bit_length()+140
    t,u=[0,0],[0,0]
    a,h=1,0
    for j in range(n):
        for i,b in enumerate((-1,1)):
            t[i]+=b**j*a
            u[i]+=b**j*h
        h=(j+1)*h+a
        a*=j+1
    g=arb.const_euler()
    S=[-6*g,-3*g*g]
    q=arb(1)
    for j in range(1,2*n+1):
        q/=j
        S[0]-=(5*(-1)**j+1)*q/j
        S[1]-=(5*(-1)**j+1)*q/(j*j)
    err=arb(0,arb(12)/f(2*n+1))
    X=[5*arb(-1).exp()*d,-arb(1).exp()*d]+[(v+err)*d for v in S]
    R=[int(v.mid().floor().unique_fmpz()) for v in X]
    assert all(abs(v-z)<2 for v,z in zip(X,R))
    L=Z([[1,0,t[0],u[0]],[0,1,t[1],u[1]],[0,0,d,0],[0,0,0,d]]).lll()
    assert abs(L.det())==d*d
    V=Q(L).inv()
    row=Q([R])*V
    y=[int(row[0,j]+Qhalf) if row[0,j]>=0 else -int(-row[0,j]+Qhalf) for j in range(4)]
    v=[int(R[i]-sum(y[j]*L[j,i] for j in range(4))) for i in range(4)]
    lim=max(map(abs,v))+5
    ranges=[]
    for j in range(4):
        rad=int(lim*sum(abs(V[i,j]) for i in range(4)))+2
        ranges.append(range(-rad,rad+1))
    best=lim
    for r in product(*ranges):
        val=max(abs(v[i]-sum(int(L[j,i])*r[j] for j in range(4))) for i in range(4))
        best=min(best,val)
    assert best>2
    return float((best-2)/arb(d).sqrt()),float((best+2)/arb(d).sqrt())
if __name__=='__main__':
    out=[(*check(n),n) for n in range(14,171)]
    print(len(out),min(out),max(out))
