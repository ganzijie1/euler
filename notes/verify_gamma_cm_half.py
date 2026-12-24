from verify_gamma_cm_pair import Q,h,pair,arb,ctx
from math import prod, factorial, gcd, lcm, log

def value(n,m,k):
    J=[*range(n,n+m+1),k]
    return sum(Q(j**(2*m),prod(j*j-i*i for i in J if i!=j))*(h(j)-h(2*j)) for j in J)

def odd(z):
    z=int(z)
    return z//(z&-z)

def test(n,m):
    F=factorial(m+1)
    L=lcm(*range(1,4*n+1))
    M=2*factorial(m)**2*L**5
    common=0
    steps=[]
    for k in range(n+m+1,2*n+1):
        u=value(n,m,k)
        assert u>0 and M%u.q==0
        common=gcd(common,int(u*M))
        steps.append(u)
    assert odd(M//(F*F))%odd(common)==0
    if n>=4*m+7:
        D=lcm(*(int(t.q) for t in steps))
        assert D%(2*F*F)==0 and common==M//D
        for j in range(n,2*n-1):
            assert h(j+2)-h(2*j+4)-h(j)+h(2*j)==Q(2*j*j+4*j+3,2*j*(j+1)*(j+2)*(2*j+1)*(2*j+3))
    return M,steps

if __name__=='__main__':
    count=0
    for n in range(8,61):
        for m in range(1,(n-4)//4+1):
            test(n,m)
            count+=1
    print('checks',count)
    ctx.prec=3000
    for n in [16,32,64,128,256]:
        m=n//8
        M,steps=test(n,m)
        a,_=pair(n,m)
        print(n,m,round(log(int(a.q)),2),round(log(M),2),round(-float((arb.const_euler()-arb(a)).log()),2))
