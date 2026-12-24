"""Find the first incompatible prefix over the 2-adic integers."""
from math import comb
def v2(i):
    return (i&-i).bit_length()-1
def check(k,p=1,q=2):
    n=1<<k
    d=(n//(12*k))|1
    K=k*(k+1)
    h=K+2*k
    assert d+h<n
    # Account for a finite shape rectangle with at least d+h nodes per axis.
    # The first h columns alone contain 2^(h+k*log2(h)+k) times the full scaled grid.
    e=h+k*h.bit_length()+2*k+5
    mod=1<<e
    def invscaled(i):
        v=v2(i)
        return ((1<<(K-v))*pow(i>>v,-1,mod))%mod
    H=sum(invscaled(i) for i in range(1,d+1))%mod
    rhs=[((p<<K)-q*H)%mod]
    for i in range(1,h):
        rhs.append((-1)**i*q*invscaled(i*comb(d+i,i))%mod)
    A=[]
    for j in range(1,min(d+h,2*e+2)):
        power=j-1-(j-1).bit_count()+k*v2(j)
        if power<e:
            A.append([(comb(d,j-i)<<power)%mod if 0<=j-i<=d else 0 for i in range(h)])
    for i in range(h):
        t=min(range(len(A)),key=lambda l:v2(A[l][i]) if A[l][i] else e)
        a=A.pop(t)
        assert a[i]
        v=v2(a[i])
        if rhs[i]%(1<<v):
            print(k,d,i,i-k*k,v-v2(rhs[i]),flush=True)
            return i
        unit=pow(a[i]>>v,-1,mod)
        a=[(b*unit)%mod for b in a[i:]]
        for row in A+[rhs]:
            if row[i]:
                c=row[i]>>v
                row[i:]=[(b-c*y)%mod for b,y in zip(row[i:],a)]
    raise AssertionError("length bound missed")
if __name__=="__main__":
    for k in range(10,17):
        check(k)

