from flint import fmpz_mat, fmpq_poly, fmpq
from math import comb,ceil,prod
from sympy import primerange,prevprime

def add(c,d,x=1):
    for i,y in d.items():
        c[i]=c.get(i,0)+x*y

def test(M):
    p=int(prevprime(M+1))
    start=M if M>=32 else M//2
    lo=ceil(M*start/40)
    hi=2*M*M//5
    h=(ceil(M/40)-1).bit_length()
    b=2**h
    aa=range(ceil(M/40),(M//5 if M>=32 else 5)+1)
    primes=list(primerange(aa[-1]+1,M+1))
    N=prod(l**10 for l in primes)
    coef=[(N//l**10)*pow(N//l**10,-1,l**10) for l in primes]
    coef[0]+=1-sum(coef)
    Q={}
    for l,c in zip(primes,coef):
        add(Q,{l*b:2*(h+1),2*l*b:-2*h,l*l:-1},c)
    def mom(f,r):
        return sum(x*comb(i,r) for i,x in f.items())
    def diff(a,i):
        z={}
        for j in range(i+1):
            t=(-1)**(i-j)*comb(i,j)
            add(z,{a*(start+j):t,aa[0]*(start+j):-t})
        return z
    gens=[Q]+[diff(a,i) for a in list(aa)[1:] for i in range(1,M)]
    H,U=fmpz_mat([[mom(z,r) for r in range(M)] for z in gens]).hnf(transform=True)
    assert H[0,0]==1 and all(H[0,r]==0 for r in range(1,M)) and U[0,0]==1
    raw=max(abs(int(e)).bit_length() for e in U.tolist()[0])
    u=fmpq_poly([0,1])
    base=1+u
    rules=[((base**start)*(2*u+u*u)**i-u**i).truncate(M) for i in range(M)]
    index=1
    for a in list(aa)[1:]:
        f=fmpq_poly([0]+[int(U[0,index+i]) for i in range(M-1)])
        index+=M-1
        for i in range(1,M):
            t=int(f[i])//(2**i-1)
            f-=t*rules[i]
            assert 0<=f[i]<2**i-1
            add(Q,diff(a,i),int(f[i]))
    # Find the integer Taylor data of Z around t=1, in powers of u.
    jets=fmpq_poly([0]+[-mom(Q,i) for i in range(1,M)])
    Z=fmpq_poly()
    for i in range(1,M):
        t=jets[i]/(2**i-1)
        assert t.denominator==1
        Z+=t*u**i
        jets-=t*((2*u+u*u)**i-u**i).truncate(M)
    # The last node is the right endpoint of the available range.
    nodes=[lo+(hi-lo)*i//(M-1) for i in range(M)]
    V=fmpz_mat([[comb(n,i) for n in nodes] for i in range(M)])
    sol=V.solve(fmpz_mat([[int(Z[i])] for i in range(M)]))
    z=fmpq_poly([0]*(hi+1))
    for i,n in enumerate(nodes):
        z[n]=sol[i,0]
    # Round coordinates modulo the shifted finite differences.
    kernel=(u-1)**M
    for i in range(lo,hi-M+1):
        t=z[i]-(z[i]+fmpq(1,2)).floor()
        z-=((-1)**M*t)*kernel.left_shift(i)
    assert z.denom()==1 and z(1)==0
    for j,c in enumerate(z.coeffs()):
        if c:
            add(Q,{2*j:1,j:-1},int(c))
    Q={j:c for j,c in Q.items() if c}
    assert all(mom(Q,r)==int(r==0) for r in range(M))
    assert all(M*M/1000<=j<=p*p for j in Q)
    for l in primerange(2,p*p+1):
        t=l
        v=0
        while t<=p*p:
            v+=sum(Q.get(i,0) for i in range(t,p*p+1,t))
            t*=l
        assert v==0
    print(M,raw,min(Q),max(Q),sum(abs(x) for x in Q.values()).bit_length(),flush=True)
if __name__=='__main__':
    for n in (20,24,32,40,50,60):
        test(n)
