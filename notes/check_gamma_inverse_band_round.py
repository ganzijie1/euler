from math import comb, gcd, lcm, factorial
from collections import defaultdict
from sympy import Matrix
from sympy.matrices.normalforms import hermite_normal_form


def test(d,H):
    N=d*d
    pairs=[(a,b) for a in range(1,H+1) for b in range(1,H+1) if a!=b and max(a,b)<=3*min(a,b)]
    def col(s,x):
        a,b=s
        return {a*x:b**d,b*x:-a**d}
    def vector(s,x):
        a,b=s
        return [(b**d*a**j-a**d*b**j)*x**j for j in range(d)]+[0]+[(a*b*x)**d*(t==s) for t in pairs]
    cols=[]
    for s in pairs:
        a,b=s
        r=(N+min(s)-1)//min(s)
        cols.extend(vector(s,x) for x in range(r,r+d+1))
        assert max(s)*(r+d+1)<=16*N
        vs=[vector(s,r+j) for j in range(d+2)]
        assert all(not sum((-1)**i*comb(d+1,i)*v[i] for i in range(d+2)) for v in zip(*vs))
        if s==(2,1):
            continue
        for x in range(r,r+d):
            assert 2*max(s)*x<=16*N
            y=defaultdict(int)
            v=[0]*len(cols[0])
            for k,t,u in ((1,s,2*x),(-2**d,s,x),(-b**d,(2,1),a*x),(a**d,(2,1),b*x)):
                for i,f in col(t,u).items():
                    y[i]+=k*f
                v=[i+k*j for i,j in zip(v,vector(t,u))]
            assert not any(y.values()) and not any(v)
    log=[3*(d.bit_length()-1)*(s==(2,1)) for s in pairs]
    r=0
    while True:
        u=0
        while 2**u*3**r<N:
            u+=1
        m=2**u*3**r
        if r:
            pair=(3,2**(last-u))
            log[pairs.index(pair)]+=1
        c=[m**j for j in range(d+1)]+[m**d*z for z in log]
        if r:
            assert all(0==pair[1]**d*i-3**d*j-k for i,j,k in zip(c,cols[-1],vector(pair,m//3)))
        cols.append(c)
        if not u:
            break
        last=u
        r+=1
    ls=[]
    for j in range(d):
        ls.append(gcd(*(abs(b**d*a**j-a**d*b**j) for a,b in pairs)))
    target=12**d*factorial(d)*lcm(*ls)
    matrix=Matrix(cols).T
    # Independent minor: one full dilation block, one pivot per other
    # formal log, plus the first smooth mass column.
    chosen=list(range(d+1))+[i*(d+1) for i in range(1,len(pairs))]+[len(pairs)*(d+1)]
    modulus=abs(int(matrix[:,chosen].det(method='domain-ge')))
    assert modulus>0
    hnf=hermite_normal_form(matrix,D=modulus)
    assert hnf.rows==hnf.cols
    vec=hnf.inv()[:,d]
    b=lcm(*(int(z.q) for z in vec))
    assert b%factorial(d)==0 and target%b==0
    print('degree, cutoff, mass, dimension',d,H,b,hnf.rows,flush=True)


if __name__=='__main__':
    for d,H in [(4,4),(4,5),(4,6),(16,4)]:
        test(d,H)
