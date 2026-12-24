from math import lcm,prod,gcd,isqrt
from fractions import Fraction as Q
from collections import Counter
from sympy import factorint


def add(b,p,t=1):
    for i,c in p.items():
        b[i]+=c*t


def A(j):
    return Counter({j:1,2*j:1,2*j+1:-1})


def P(j):
    p=A(2*j)
    add(p,A(j),-1)
    return p


def X(j):
    x=Counter({2*j:1,2*j+1:-1,2*j+4:-1,2*j+5:1})
    add(x,{j:-1,j+1:2,j+2:-1})
    return x


def represent(J,dyadic=False):
    d=lcm(*range(1,18*J+1))
    h=[0]
    for i in range(1,18*J+1):
        h.append(h[-1]+d//i)
    def R(b):
        return sum(x*(h[i-1]+4*h[i]+h[i+1]) for i,x in b.items())
    base=Counter()
    unit=A(J)
    add(unit,P(J),1-J.bit_length())
    v=R(unit)
    if dyadic:
        H=isqrt(J)
        assert H**2==J and H%2==0
        u=R(P(J))*(H//2)
        B,t=min(((i,t) for i in range(1,H+1) for t in range(-H,H+1) if t),
                key=lambda pair:abs((v*pair[0]+u*pair[1]+d//2)%d-d//2))
        power=H*t
        add(base,P(J),power//2)
    else:
        for j in range(J,2*J):
            add(base,{2*j+1:1,2*j:-1})
        u=R(base)
        B=min(range(-J,J+1),key=lambda i:abs((u+v*i+d//2)%d-d//2))
        power=1
    add(base,unit,B)
    target=round(Q(R(base),d))
    delta=target*d-R(base)
    packets=[]
    for j in range(J,2*J):
        p=P(j)
        add(p,P(2*j),-1)
        assert R(p)>0
        packets.append(p)
    step=sum(map(R,packets))
    turns=delta//step
    for p in packets:
        add(base,p,turns)
    for p in packets:
        if R(base)>=target*d:
            break
        add(base,p)
    z=Q(target*d-R(base),d)
    blocks=[prod(range(j,j+6)) for j in range(J,40*J+1)]
    D=lcm(*blocks)
    assert D%(120*d)==0
    vals=[D//a for a in blocks]
    gs=[0]
    for x in vals:
        gs.append(gcd(x,gs[-1]))
    assert gs[-1]==1
    rem=int(z*D/120)
    c=[0]*len(vals)
    for i in range(len(c)-1,0,-1):
        mod=gs[i]//gs[i+1]
        c[i]=(rem//gs[i+1])*pow(vals[i]//gs[i+1],-1,mod)%mod
        rem-=vals[i]*c[i]
    assert rem%vals[0]==0
    c[0]=rem//vals[0]
    mean=z*D/(120*sum(vals))
    assert sum(x*y for x,y in zip(vals,c))==mean*sum(vals)
    shifts=[]
    prefix=weight=0
    for i in range(len(c)-1):
        prefix+=vals[i]*c[i]
        weight+=vals[i]
        shifts.append(round(Q(prefix*mean.denominator-mean.numerator*weight,
                              mean.denominator*(J+i)*vals[i])))
    for i,shift in enumerate(shifts):
        j=J+i
        c[i]-=shift*j
        c[i+1]+=shift*(j+6)
    assert max(abs(x-mean) for x in c)<=40*J+6
    out=base.copy()
    for j,x in enumerate(c,J):
        add(out,X(j),2*(2*j+1)*x)
        add(out,X(j+2),-2*(2*j+9)*x)
    D=lcm(*range(1,max(out)+2))
    powers=Counter()
    s=0
    check=0
    for i in range(1,max(out)+1):
        s+=D//i
        check+=out[i]*(6*s-D//(i*(i+1)))
        if out[i]:
            add(powers,factorint(i*(i+1)),out[i])
    assert sum(out.values())==B and check==target*D
    assert powers[2]==power and all(p==2 or not x for p,x in powers.items())
    print(J,B,power,target,max(map(abs,out.values()))/J**2,flush=True)


if __name__=='__main__':
    for k in range(2,9):
        represent(2**k)
