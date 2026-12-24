from math import comb,factorial
from sympy import primerange

def values(j,N):
    A=[0]*(N+1)
    for k in range(1,N//j+1):
        z=[0]*(N+1)
        for h in range(j*k+1):
            c=(-1)**(j*k-h)*comb(j*k,h)
            t=(2-j)*k+h
            c*=t**(j*k)
            for n in range(j*k,N+1):
                z[n]+=c
                c*=t
        for n in range(j*k,N+1):
            q,r=divmod(z[n],k*factorial(k))
            assert not r
            A[n]+=(-1)**(k-1)*q
    return A

def mul(a,b):
    return [sum(comb(n,k)*a[k]*b[n-k] for k in range(n+1)) for n in range(len(a))]

if __name__=='__main__':
    N=120
    x=values(3,N)
    y=values(4,N)
    u=[4*a-3*b-2*(n==1) for n,(a,b) in enumerate(zip(x,y))]
    print(u[:14])
    stack=[x]
    for j in range(4):
        stack.append(mul(stack[-1],u))
    count=0
    for p in primerange(2,N+1):
        left=stack[-1]
        for l in range(1,min(4,N//p)+1):
            left=[left[n+p]-left[n+1] for n in range(len(left)-p)]
            for n,a in enumerate(left):
                assert (a-2**l*factorial(4)//factorial(4-l)*stack[4-l][n])%p==0
                count+=1
        for n in range(N-p+1):
            assert (u[n+p]-u[n+1]-2*(n==0))%p==0
    print(count,'OK')
