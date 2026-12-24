from collections import Counter
from sympy import factorint
from flint import fmpq_mat


def check(N):
    A=N//7+1+N//7%2
    nodes=list(range(A,N+1,2))
    factors={n:factorint(n) for n in nodes}
    pp=sorted(set(p for f in factors.values() for p in f))
    V=fmpq_mat([[1]*len(nodes)]+[[factors[n].get(p,0) for n in nodes] for p in pp])
    def x(l):
        d=0
        while l<A:
            d+=1
            l*=3
        u=Counter({l:1})
        u[A]+=d
        u[3*A]-=d
        return u
    rows=[]
    for i in range(3,N+1,2):
        for j in range(i,N//i+1,2):
            w=x(i*j)
            w.update(x(1))
            w.subtract(x(i))
            w.subtract(x(j))
            assert sum(abs(v) for v in w.values())<=8
            rows.append([w[n] for n in nodes])
    R=fmpq_mat(rows)
    assert not any((V*R.transpose()).entries())
    assert V.rank()+R.rank()==len(nodes)
    return len(rows)


if __name__=='__main__':
    print(sum(check(n) for n in range(27,304,6)))
