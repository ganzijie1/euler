"""Integer tests of the leading terms and of exceptional lengths."""
from math import gcd
from sympy import primerange


def val(x,p):
    assert x
    v=0
    while x%p==0:
        x//=p
        v+=1
    return v


def test_scale(p, limit):
    maximum=0
    leaders=[]
    power=1
    level=0
    table=[None]
    checks=0
    for n in range(1,limit+1):
        if n==power*p:
            power*=p
            level+=1
        v=val(n,p)
        height=n+v*(p-1)
        if height>maximum:
            maximum=height
            leaders=[]
        if height==maximum:
            leaders.append((n,v))
        signedsum=sum((-1)**((maximum-i)//(p-1))*pow(i//p**a,-1,p)
                      for i,a in leaders)%p
        table.append((maximum,signedsum))
        if level<2:
            continue
        s=level-2
        while s and table[n//p**s][1]==0:
            s-=1
        top,residue=table[n//p**s]
        R=1+(n-1)//((power//p)*(p-1))
        if residue:
            assert (top-1)//(p-1)>R,(p,n)
        else:
            v=val(n+1,p)
            assert (n+1)//p**v<p,(p,n)
            predicted=v-1 if p>2 else 2*v-3
            if n!=7:
                assert n-(p-1)*(level+1+predicted+R)>0,(p,n)
        checks+=1
    return checks


def test_tail(p, power, t):
    M=t*p**power
    # z^(p-1) reduced by (1-(1-z)^p)/z
    from math import comb
    modulus=p**(5*power+6)
    reduction=[(-1)**(j+p)*comb(p,j+1) for j in range(p-1)]
    v=[0]*(p-1)
    for i in range(1,M):
        w=v[-1]
        v=[(a+w*b)%modulus for a,b in zip([0]+v[:-1],reduction)]
        s=val(i,p)
        v[0]=(v[0]+p**(power-s)*pow(i//p**s,-1,modulus))%modulus
    result=min((p-1)*val(a,p)+j for j,a in enumerate(v) if a)
    expected=power-1 if p>2 else 2*power-3
    assert result==(p-1)*(power+expected),(p,power,t,result)


if __name__=='__main__':
    print(sum(test_scale(p,50000) for p in primerange(2,80)))
    for p in primerange(2,20):
        for power in range(3 if p==2 else 2, 12 if p==2 else 4):
            for t in range(1,p):
                if t*p**power<20000:
                    test_tail(p,power,t)
    print('ok')
