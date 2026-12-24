from flint import fmpq, fmpz_mat
from math import lcm, comb


def check():
    p,q = [fmpq(0),fmpq(1)],[1,2]
    for j in range(1,180):
        p.append(2*(j+1)*p[-1]-j*j*p[-2]-1+fmpq(2,j+1))
        q.append(2*(j+1)*q[-1]-j*j*q[-2])
    count = 0
    for n in range(4,18):
        N = n-2
        for m in (0,1,2,7,19,40):
            L = lcm(*range(1,m+2*n+1))
            a = m+2
            def entry(i,j):
                return ((-1)**(i+j)*(a+i+j)*comb(a+i+N-1,N-1-j)*comb(a+j+N-1,N-1-i)*
                        comb(a+i+j-1,i)*comb(a+i+j-1,j))
            inv = fmpz_mat([[entry(i,j) for j in range(N)] for i in range(N)])
            C = fmpz_mat([[L//(a+i+j) for j in range(N)] for i in range(N)])
            assert C*inv==fmpz_mat([[L*int(i==j) for j in range(N)] for i in range(N)])
            K = 2*L*(N*(N+m+1)-2)
            for x in (-1,0,1,7):
                v = [L*(p[m+i]-x*q[m+i]) for i in range(2*n-1)]
                assert all(t.q==1 for t in v)
                u = fmpz_mat([[int(v[i+j]) for j in range(n)] for i in range(n)]).snf()
                r = (N-1)//3
                assert K%u[r,r]==0
                d = n-1
                size = 3*d+1
                mult = lcm(*range(1,m+6*d+3))
                vr = [mult*(p[m+i]-x*q[m+i]) for i in range(6*d+3)]
                rect = fmpz_mat([[int(vr[i+j]) for j in range(5*d+3)] for i in range(n)])
                last = rect.snf()[d,d]
                assert last and (2*mult*(size*(size+m+1)-2))%last==0
                count += 1
    print(count)


if __name__=="__main__":
    check()
