from flint import fmpq as Q
from sympy import primerange


def verify(limit, bound):
    h=[Q(1)]
    for i in range(1,limit+1):
        h.append(-sum(h[i-j]/(j+1) for j in range(1,i+1)))
    values=[]
    for m in range(1,max(2*bound,limit)+1):
        acc=Q(0)
        row=[1]
        for i in range(1,limit+1):
            acc-=h[i]/i
            row.append(acc)
        values.append(row)
        h=[Q(1)]+[h[i]-h[i-1] for i in range(1,limit+1)]
    counts=[0]*6
    for p in primerange(3,bound):
        for n in range(p,limit+1):
            k,a=divmod(n,p)
            u,t=divmod(k,p-1)
            if a==p-1 or k%p==0 or any((k-i)%p**i==0 for i in range(1,k) if p**i<=k):
                continue
            r=a+t-p+1
            modulus=p**(p*u+t+1)
            lost=sum(int(row[n].q)%modulus!=0 for row in values[:p-1])
            assert lost<=(0 if r<0 else min(a,t)),(n,p,lost)
            if r>=2 and abs(2*a-p+1)>2:
                upper=min(a,t,max(0,2*a-p+1)+max(0,2*t-p+1))
                assert lost<=upper
                d=(3*n//4).bit_length()-1
                if d%p and pow(2,t,p)!=1:
                    base=values[2**d-1][n]
                    bad=sum(int((base-d*(values[2*m-1][n]-values[m-1][n])).q)%modulus!=0
                            for m in range(1,p))
                    assert bad<=upper,(p,n,a,t,bad,upper)
                    counts[4]+=1
                    counts[5]+=bad
            counts[int(r>=0)]+=1
            counts[2]+=lost
            counts[3]+=p-1
    print(counts)


if __name__=='__main__':
    verify(420,100)
