"""Check uniform rational-approximation hypotheses by exact Binet bounds."""
from flint import fmpq

def enclosure(k):
    n=1<<k
    T=sum(fmpq(2,(2*j+1)*3**(2*j+1)) for j in range(2*n))
    S=sum(fmpq.bernoulli(2*j)/(2*j*n**(2*j)) for j in range(1,n+1))
    lo=fmpq.harmonic(n)-k*T-fmpq(1,2*n)+S-fmpq(k,81**n)
    hi=lo+fmpq(k,81**n)+fmpq(4,5**(2*n+2))
    return lo,hi

def check(k,start,end):
    lo,hi=enclosure(k)
    scale=10**(9*end)
    v=int((lo*scale).floor())
    assert hi*scale<v+2
    x,y=v,scale
    a,b,c,d=0,1,1,0
    rows=[]
    while y and d<10**(4*end):
        h,r=divmod(x,y)
        x,y=y,r
        a,b,c,d=c,d,a+h*c,b+h*d
        if d<10**(4*start):
            continue
        assert max(abs(d*v-c*scale),abs(d*(v+2)-c*scale))*d<scale
        if rows:
            assert d**40<=rows[-1]**41
        else:
            assert d**10<=10**(41*start)
        rows.append(d)
    assert rows[-1]>=10**(4*end)
    print(k,start,end,len(rows),max(q//p for p,q in zip(rows,rows[1:])),flush=True)

if __name__=='__main__':
    check(11,80,300)
