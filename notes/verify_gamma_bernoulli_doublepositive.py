from math import gcd,lcm


def build(N,s,a):
    A,C,B=(N+6)//7,(N+4)//5,N//2
    j=(A-1).bit_length()
    L=2**j
    J=2*lcm(*range(1,N+1))
    def f(n):
        return sum(J//i for i in range(1,n+1))-J//(2*n)
    def d(n):
        return 4*n*(n+1)*(2*n+1)
    def D(n):
        return f(n)-f(2*n)
    for n in (A,C,B-1):
        assert (D(n+1)-D(n))*d(n)==J
    width=D(B)-D(A)
    c=(s*f(L)+s*j*D(B)-a*J+width//2)//width
    if not 0<c<s*j:
        return
    w=[0]*(N+1)
    w[L]=s
    def add(n,t):
        w[n]+=t
        w[2*n]-=t
    add(A,c)
    add(B,s*j-c)
    num=a*J-s*f(L)-c*D(A)-(s*j-c)*D(B)
    moduli=[1]
    for n in range(C,B):
        moduli.append(lcm(moduli[-1],d(n)))
    assert moduli[-1]%J==0
    # Keep the remaining rational amount reduced on the current denominator grid.
    num*=moduli[-1]//J
    b={}
    for n in reversed(range(C+1,B)):
        H,U=moduli.pop(),moduli[-1]
        m=H//U
        t=(num*pow(H//d(n),-1,m))%m
        b[n]=t
        num=(num-t*(H//d(n)))//m
    b[C]=num
    # Reduce by exact two-term relations, keeping the partial projection small.
    H=4*J
    tail=0
    for n in reversed(range(C+1,B)):
        h=d(n)//(4*n)
        assert H%d(n)==0
        tail+=b[n]*(H//d(n))
        unit=H//(4*n)
        t=(tail+unit//2)//unit
        tail-=t*unit
        b[n]-=t*h
        b[n-1]+=t*(d(n-1)//(4*n))
    for n,t in b.items():
        add(n+1,t)
        add(n,-t)
    return w


def check(w,s,a):
    N=len(w)-1
    J=2*lcm(*range(1,N+1))
    z=[0]*(N+1)
    H=F=inv=first=second=0
    low1=low2=0
    for i in range(1,N+1):
        H+=J//i
        F+=w[i]*(H-J//(2*i))
        inv+=w[i]*(J//i)**2
        first+=w[i]
        second+=first
        low1,low2=min(first,low1),min(second,low2)
        z[i]+=w[i]
    # Only powers of two and doubling pairs occur in this construction.
    for i in range(N,1,-1):
        if i%2:
            assert z[i]==0
        else:
            z[i//2]+=z[i]
            z[0]+=z[i]
    assert z[1]==s and z[0]==0 and F==a*J and first==s
    assert not any(w[:(N+6)//7])
    return low1,low2,inv/J**2,0<inv and N*inv**2<=J**4


if __name__=='__main__':
    for N in (60,120,240,480,960,1920,3840,7680):
        for s in range(N//6,N*2):
            a=s*57721566490153//10**14
            if s*57721566490153-a*10**14>10**14//(10*int(N**.5)):
                continue
            w=build(N,s,a)
            if w:
                res=check(w,s,a)
                print(N,s,a,res,flush=True)
                if res[1]==0 and res[-1]:
                    break
