from math import comb, factorial as f, log, prod
from flint import fmpz_mat as Mat

def matrix(N,m):
    def entry(j,l):
        a,r=divmod(j+l,m)
        return 0 if r else (-1)**a*f(a)
    return [[entry(j,l) for j in range(N+1)] for r in range(m) for l in range(m-r,N+m-2*r+1,m)]

def test(N,d,e):
    rows=[]
    for m in (d,e):
        A=matrix(N,m)
        assert abs(Mat(A).det())==prod(f(j//m)*f(j//m+1) for j in range(N+1))
        for j in range(N+1):
            i,r=divmod(j,m)
            rows.append([(-1)**(k//m)*comb(k//m,i)*f(i)*f(1+k//m) if k%m==r else 0 for k in range(N+1)])
    base=rows[N+1:]
    for v in rows[:N+1]:
        for i in range(N+1):
            if not v[i]:
                continue
            u=base[i]
            while v[i]:
                c=u[i]//v[i]
                u,v=v,[a-c*b for a,b in zip(u,v)]
                for j in range(i+1,N+1):
                    if v[j]:
                        t=v[j]//base[j][j]
                        if t:
                            for h in range(j,N+1):
                                v[h]-=t*base[j][h]
            base[i]=u
    answer=abs(prod(t[i] for i,t in enumerate(base)))
    if N<=18:
        H=Mat(matrix(N,d)+matrix(N,e)).hnf()
        assert answer==int(prod(H[i,i] for i in range(N+1)))
    return answer
def check(n):
    M=Mat([[(-1)**(j+k)*f(j+k+1) for j in range(n)] for k in range(n)])
    B=Mat([[comb(j,i)*f(j+1)//f(i+1) for i in range(n)] for j in range(n)])
    assert B*M*B.transpose()==Mat([[f(i)*f(i+1) if i==j else 0 for j in range(n)] for i in range(n)])
if __name__=='__main__':
    check(45)
    for d,e in [(1,2),(2,3),(3,4),(1,5)]:
        for N in [16,32,64,96]:
            I=test(N,d,e)
            main=(1/e-d/(4*e*e))*N*N*log(N)
            print(d,e,N,round(log(I),3),round((log(I)-main)/(N*N),4))
