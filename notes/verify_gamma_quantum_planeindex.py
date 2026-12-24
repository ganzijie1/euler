"""Compare local index calculations with Hermite normal form."""
from flint import fmpz_mat, fmpq
from sympy import primerange
from math import factorial,isqrt


def valuation(z,p):
    if not z:
        return 10**8
    return ordint(z.p,p)-ordint(z.q,p)


def ordint(x,p):
    v=0
    while x%p==0:
        x//=p
        v+=1
    return v


def test(N,mode):
    H=[fmpq(0)]
    h=0
    data=[]
    for i in range(1,3*N):
        H.append(H[-1]+fmpq(1,i))
        bits=i.bit_length()
        l=sum(fmpq(2,(2*k+1)*3**(2*k+1)) for k in range(bits))
        shift=[0,max(0,isqrt(4*i)-8),max(0,isqrt(int(2*i/(l*l)))-6)][mode]
        while factorial(i+h+1)*(1<<shift)<=factorial(i)**2:
            h+=1
        if i>=N:
            M=factorial(i)**2//factorial(h)
            data.append((M,2*H[i]+H[h],h))
    rows=[]
    for m,c,r in data:
        rows.extend([[m,0],[-int(m*c),m]])
    base=fmpz_mat(fmpz_mat(rows).hnf().tolist()[:2])
    index=abs(base.det())
    pred=1
    gap=N-data[0][2]
    for p in primerange(2,3*N):
        v=[ordint(m,p) for m,_,_ in data]
        i=v.index(min(v))
        r=min([v[i]]+[s+valuation(z[1]-data[i][1],p) for s,z in zip(v,data)])
        if p>4*gap and p*p>3*N and max(j+N-u[2] for j,u in enumerate(data))<4*gap and data[2*gap][2]>=N:
            assert v[i]==r==N//p
        pred*=p**(r+v[i])
    assert index==pred


if __name__=='__main__':
    for mode in range(3):
        for n in [8,11,16,22,29,41,55,73,101]:
            test(n,mode)
    print('27 plane indices agree with local calculations')
