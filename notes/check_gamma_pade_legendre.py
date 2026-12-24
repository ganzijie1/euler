from flint import fmpq as Q, fmpq_mat


def coeff(r):
    u = [(-1)**(j-1)*Q.bernoulli(2*j)/(2*j) for j in range(1,2*r+1)]
    A = fmpq_mat([[u[i+j+1] for j in range(r)] for i in range(r)])
    q = A.solve(fmpq_mat([[-u[i]] for i in range(r)]))
    return [Q(1)]+list(q.entries()),u


def correction(q,u,N):
    t = -N*N
    acc,den,num = Q(0),Q(1),Q(0)
    for j,x in enumerate(q[1:]):
        acc = acc*t+u[j]
        num -= x*acc
        den += x*t**(j+1)
    return num/den


def check(p,a):
    m = p**a
    r = ((p-1)//2)*m-1
    H = sum(Q(1,i) for i in range(1,m))
    q,u = coeff(r)
    for N in range(1,p+2):
        F = correction(q,u,N)
        delta = F - (2 if N%p else -2)*H/p
        assert delta.denominator%p != 0 and delta.numerator%p == 0,(N,p,a)
    print(p,a,r,'ok')


if __name__ == '__main__':
    for p,a in [(3,1),(3,2),(3,3),(3,4),(5,1),(5,2),(7,1),(11,1),(13,1)]:
        check(p,a)
