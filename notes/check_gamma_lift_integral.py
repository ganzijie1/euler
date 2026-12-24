"""Compare integral derivatives for Ein and rational-limit controls."""
from math import comb, factorial
from flint import nmod_mat


def check(p):
    m = p*p
    f = [factorial(i) for i in range(m)]
    table = [[(i, comb(k,i)%p) for i in range(k+1) if comb(k,i)%p]
             for k in range(m)]

    def mul(a,b):
        return [sum(c*a[i]*b[k-i] for i,c in row)%p
                for k,row in enumerate(table)]

    def seq(d, control=False):
        out = [0]*m
        for k in range(1,(m-1)//d+1):
            den = f[k] if control else k*f[k]
            assert f[d*k]%den == 0
            out[d*k] = (-1)**(k-1)*(f[d*k]//den)
        return out

    unit = [1]+[0]*(m-1)
    log = [0,0]+[(-1)**(k-1)*f[k-1] for k in range(2,m)]
    count = 0
    for n in sorted({2,3,5,p,p+1}):
        u,v,w = seq(n),seq(n+1),seq(n,True)
        a = [(n+1)*i-n*j for i,j in zip(u,v)]
        if n==2 and p>=5:
            assert (a[2*p]+6)%p == w[2*p]%p == 0
        for t in [0,1]:
            x = mul([1,1]+[t]*(m-2),[1]+[-z for z in w[1:]])
            h = mul(x,log)
            x[0] = 0
            for base in [a,w]:
                y = [(i+j)%p for i,j in zip(h,base)]
                assert (x[1],y[1],x[p],y[p]) == (1,0,t,p-1)
                rows = []
                xx = unit
                for i in range(p):
                    r = xx
                    for j in range(p):
                        rows.append(r)
                        r = mul(r,y)
                    xx = mul(xx,x)
                assert nmod_mat(rows,p).rank()==m
                count += 1
    print(p,m,count)


if __name__ == "__main__":
    for p in [2,3,5,7,11]:
        check(p)
