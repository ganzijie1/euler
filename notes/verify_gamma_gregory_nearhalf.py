from flint import fmpq as Q, arb, ctx
from sympy import primerange
from math import factorial


def run(n):
    h=[Q(1)]
    for j in range(1,n+1):
        h.append(-sum(h[j-i]/(i+1) for i in range(1,j+1)))
    ctx.prec=2*n+100
    primes=[p for p in primerange(5,n+1) if p*p>n and n<(n//p+1)*(p-1)]
    count=0
    result=[]
    for m in range(1,n+1):
        val=-sum(h[k]/k for k in range(1,n+1))
        result.append(val)
        assert (-1)**(m-1)*(arb.const_euler()+arb(m).log()-arb(val))>0
        for p in primes:
            b=n//p
            t=val*p**(b+1)*b*factorial(b)
            assert int(t.q)%p and (int(t.p)+pow(m,b,p)*int(t.q))%p==0
            count+=1
        h=[h[0]]+[h[k]-h[k-1] for k in range(1,n+1)]
    print(n,count)
    return result


if __name__=='__main__':
    run(120)
    v=run(360)
    from flint import fmpq_mat as Mat
    tags=[(7,0),(4,2),(1,4),(6,1)]
    for sign in [1,-1]:
        w=Mat([[1]*4,[i for i,j in tags],[j for i,j in tags],[1,0,0,0]]).solve(Mat([[1],[0],[0],[sign]]))
        y=sum(w[l,0]*v[2**i*3**j-1] for l,(i,j) in enumerate(tags))
        err=arb.const_euler()-arb(y)
        assert 0 < -sign*err < arb(3)/10**106
        print(sign,w.entries(),err.str(9),len(str(int(y.q))))
