from flint import fmpz_poly as P, fmpz_mat as Mat
from math import factorial as fac
x=P([0,1])
def lattice(f,N):
    rows=[]
    for i in range(N+1):
        j,r=divmod(i,f.degree())
        a=x**r*f**j*(fac(N)//fac(j))
        rows.append([a[k] for k in range(N+1)])
    return rows
def index(f,g,N):
    h=f*g//f.gcd(g)
    A,B,C=[lattice(t,N) for t in (f,g,h)]
    S=Mat(A+B).hnf()
    det=1
    for i in range(N+1):
        det*=abs(S[i,i])
    return int(abs(Mat(C).det())*det//abs(Mat(A).det()*Mat(B).det()))
if __name__=='__main__':
    count=0
    for D in range(1,6):
        for N in [6,10,15,20,32,40]:
            for f,g in [(x**D,x**(D-1)*(x+1)),(x**D,(x+1)**D),(x**D,x**(D+1)),(x**D+1,x**D+2)]:
                assert index(f,g,N)==1
                count+=1
    print(count)
    def v(k,p):
        s=0
        while k:
            k//=p
            s+=k
        return s
    for m in [2,3,4,5,6,10,15,30]:
        for D in [1,2,3]:
            for N in [12,24,32]:
                t=index(x**D,x**(D-1)*(x+m),N)
                for p in [2,3,5]:
                    if not m%p:
                        t,rem=divmod(t,p**sum(v(k//D,p)-v(k//(D+1),p) for k in range(N+1)))
                        assert rem==0
                assert t==1
                count+=1
    print(count)
