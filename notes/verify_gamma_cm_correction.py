from flint import fmpq as Q

def order(z):
    a=int(z)
    assert a
    return (a&-a).bit_length()-1

def val(x):
    return order(x.p)-order(x.q)

def values(n):
    r=2*Q.harmonic(n)-Q.harmonic(n*n)-Q(1,n)
    q=r+Q(1,2*n*n)
    q+=sum(Q.bernoulli(2*j)/(j*n**(2*j)) for j in range(1,2*n+1))
    q-=sum(Q.bernoulli(2*j)/(2*j*n**(4*j)) for j in range(1,n))
    return q,q-Q.bernoulli(2*n)/(2*n*n**(4*n))

for j in range(3,1001):
    assert val(Q.bernoulli(4*j)-Q.bernoulli(2*j))==1+order(j)
for l in range(1,10):
    n=2**l
    q,t=values(n)
    a,b=values(n+1)
    assert val(q)==val(a-q)==-4*n*l-l-2
    if l>=2:
        assert val(t)==val(b-t)==-4*n*l
    print(n,val(q),val(t))
