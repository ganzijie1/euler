from flint import fmpq as R,fmpq_mat as Mat
from sympy import primerange
from math import lcm


def check(n):
    H=[R(0)]
    for i in range(1,2*n):
        H.append(H[-1]+R(1,i))
    B=Mat([[R(1,i+j+1) for i in range(n)] for j in range(n)])
    K=Mat([[R(1,(i+j+1)**2) for i in range(n)] for j in range(n)])
    A=Mat([[H[i+j+1]/(i+j+1) for i in range(n)] for j in range(n)])
    M=Mat([[H[n+i]-2*H[i]+H[n-1-i] if i==j else R(1,j-i)
            for j in range(n)] for i in range(n)])
    f=M.charpoly()
    assert f==(K*B.inv()).charpoly()==(A*B.inv()).charpoly()
    assert f[1]==-n*n*f[0]
    assert f[n-1]==-2*n*(H[2*n-1]+R(1,2*n)-H[n])
    d=lcm(*(int(r.q) for r in f.coeffs()))
    count=0
    for p in primerange(max(11,n+1),2*n+1):
        if n%p==0:
            continue
        assert (d//(p**(2*n-p)))%p and d%p**(2*n-p)==0
        count+=1
    return count


if __name__=='__main__':
    print(sum(check(n) for n in range(1,31)))
