from flint import fmpq,fmpq_mat,arb,ctx
from math import comb,factorial

def weights(a,m):
    powers=[m]
    d=[(-1)**j*comb(m,j)*factorial(a+j-1)//factorial(a-1) for j in range(m+1)]
    for k in range(1,m):
        powers.append(-k*d[k]-sum(powers[i]*d[k-i] for i in range(1,k)))
    b=fmpq_mat([[comb(a+i,k)*factorial(k) for i in range(m)] for k in range(m)])
    v=b.solve(fmpq_mat([[s] for s in powers]))
    return [v[i,0] for i in range(m)]

def trace(a,m):
    w=weights(a,m)
    h=sum(fmpq(1,k) for k in range(1,a))
    r=fmpq(0)
    for j in range(m):
        h+=fmpq(1,a+j)
        r+=h*w[j]
    e=arb(r)/m-arb(factorial(a+m-1)//factorial(a-1)).log()/m-arb.const_euler()
    return r/m,e,w

if __name__=="__main__":
    ctx.prec=800
    for n in [2,3,4,5,6,8,10,16,20,30,40,60]:
        r,e,w=trace(n,n)
        print(n,r if n<10 else r.q.bit_length(),e.str(8),w if n<10 else max(abs(v).p.bit_length() for v in w))
