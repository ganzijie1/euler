"""Independent integer verification, standard library only."""
import json
from pathlib import Path
from math import lcm


def check(N,w):
    assert N%6==3 and len(w)*N.bit_length()<=3*N
    assert all(n%2 and N<7*n<=7*N and type(c)==int and 0<abs(c)<=N**8
               for n,c in w.items())
    e=[0]*(N+1)
    for n,c in w.items():
        p=2
        while p*p<=n:
            while n%p==0:
                e[p]+=c
                n//=p
            p+=1
        if n>1:
            e[n]+=c
    e[3]-=1
    assert not any(e)
    L=lcm(*range(1,2*N+1))
    H=0
    a=0
    for n in range(1,N+1):
        H+=L//n
        a+=w.get(n,0)*(H-L//(2*n))
    assert a%L==0
    num=sum(c*d*(L//(i+j))**2 for i,c in w.items() for j,d in w.items())
    assert 0<num<L**2
    print(N,len(w),sum(w.values()),a//L,num/L**2)


if __name__=='__main__':
    data=json.loads(Path(__file__).with_name('gamma_bernoulli_oddsparsecoset.json').read_text())
    assert len(data)==19
    for n,row in data.items():
        check(int(n),{int(j):c for j,c in row.items()})
