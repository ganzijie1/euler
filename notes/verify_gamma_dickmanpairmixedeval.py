from verify_gamma_dickmanpairmixedmoment import matrix,Mat
from flint import fmpq_mat
from math import prod,factorial
def test(ms,N):
    H=Mat(sum([matrix(N,m) for m in ms],[])).hnf()
    B=Mat([[H[i,j] for j in range(N+1)] for i in range(N+1)])
    D=int(B[N,N])
    Q=fmpq_mat(B).inv().transpose()
    assert all((v*D).q==1 for r in Q.tolist() for v in r)
    for b in [0,1,2,3]:
        rows=[]
        for j in range(N+1):
            rows.append([b**j]+[sum((-1)**k*factorial(k)*b**(j-k*m) for k in range(1+j//m)) for m in ms])
        R=Q*Mat(rows)*D
        K=len(ms)+1
        A=[[int(t)%D for t in r] for r in R.tolist()]
        if b==1:
            T=sum((-1)**j*factorial(j) for j in range(2*N+4))
            assert all((t-T*r[0])%D==0 for r in A for t in r[1:])
        H=Mat(A+[[D*int(i==j) for i in range(K)] for j in range(K)]).hnf()
        assert prod(H[i,i] for i in range(K))==D**(K-1)
if __name__=='__main__':
    count=0
    for ms in [(1,),(1,2),(1,3),(2,3),(1,2,3),(2,3,4,5)]:
        for n in range(1,17):
            test(ms,n)
            count+=4
    print(count)
