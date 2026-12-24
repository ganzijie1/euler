from math import comb,gcd,lcm
from fractions import Fraction as F
from sympy import factorint


def solve(coeff,target):
    history=[]
    g=0
    for c in coeff:
        history.append(g)
        g=gcd(g,c)
    assert target%g==0
    v=[0]*len(coeff)
    for i in range(len(coeff)-1,0,-1):
        h=history[i]
        t=gcd(coeff[i],h)
        v[i]=(target//t*pow(coeff[i]//t,-1,h//t))%(h//t)
        target-=coeff[i]*v[i]
    assert target%coeff[0]==0
    v[0]=target//coeff[0]
    return v


def test(a,s,B,T):
    r=a.bit_length()-1
    d=8*a-1
    w=[0]*(16*a+1)
    H=[F(0)]
    for j in range(1,len(w)):
        H.append(H[-1]+F(1,j))
    def add(j,g,c,k):
        for i in range(k+1):
            t=c*(-1)**(k-i)*comb(k,i)
            w[j+i]+=t
            w[g*(j+i)]-=t
    w[a]=B
    add(a,2,B*r,0)
    for l in range(1,s+1):
        z=sum(comb(j,l)*c for j,c in enumerate(w))
        v=solve([1-g**l for g in range(2,s+2)],-z)
        for g,c in enumerate(v,2):
            add(a if g==2 else a//(s+2),g,c,l)
    diff=T-sum(h*c for h,c in zip(H,w))
    row=[sum(F((-1)**i*comb(s,i),(2*j+2*i+1)*(2*j+2*i+2)) for i in range(s+1)) for j in range(a,d-s+1)]
    L=lcm(*(t.denominator for t in row))
    assert L%diff.denominator==0
    v=solve([int(t*L) for t in row],int(diff*L))
    for j,c in enumerate(v,a):
        add(j,2,(-1)**(s+1)*c,s+1)
    assert sum(w)==B and sum(h*c for h,c in zip(H,w))==T
    assert all(sum(c*j**k for j,c in enumerate(w))==0 for k in range(1,s+1))
    logs={}
    for j,c in enumerate(w):
        if c:
            for p,h in factorint(j).items():
                logs[p]=logs.get(p,0)+c*h
    assert not any(logs.values())
    for b in (2,3,5,6,17):
        M=b**(s+1)
        assert (sum(c*pow(1+b*j,-1,M) for j,c in enumerate(w))-B)%M==0


if __name__=='__main__':
    for a in (16,32,64):
        for s in range(1,11):
            test(a,s,1,1)
            test(a,s,19,11)
        print(a,'passed')
