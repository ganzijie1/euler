from sympy import primerange,isprime

def diff(v,q):
    a=[]
    while v:
        a.append(v[0])
        v=[(y-x)%q for x,y in zip(v,v[1:])]
    return a
M=410
n=c=0
for q in primerange(3,M):
    def h(x):return (pow(x,q-1,q*q)-1)//q if x%q else 0
    def f(x):
        while x%q==0:x//=q
        return h(x)
    A=diff([h(i) for i in range(1,2*q)],q)
    assert (A[q-2]*2+1)%q==0
    B=diff([f(i) for i in range(1,M+1)],q)
    C=[0]*M
    Q=1
    while Q<=M:
        for j,v in enumerate(A):
            i=Q*(j+1)-1
            if i>=M:break
            C[i]=(C[i]+v)%q
        Q*=q
    assert B==C
    Q=q
    r=0
    for N in range(q,M+1):
        if N==Q:
            B[N-1]=(B[N-1]-A[q-1])%q
            Q*=q
        if B[N-1]:r=N-1
        if N==q:r=max(i for i in range(q) if B[i])
        if N<Q//q+Q//(q*q):
            n+=1
            assert r==(q-1)*(Q//(q*q))-1
        if isprime(N) and q<N<q*q and q>=5:
            b=N//q
            assert r>b*q or (r-b)%(q-1)
            c+=1
print(n,c)
