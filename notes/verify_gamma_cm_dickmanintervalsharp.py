from flint import fmpq as Q,fmpq_mat as Mat
from math import comb
count=0
for r in range(1,10):
    for m in [1,2,3,6,9,16,25,32]:
        G=Mat([[Q(1,r+i+j) for j in range(m+1)] for i in range(m+1)])
        H=Mat([[Q(1,(r+i+j)**2) for j in range(m+1)] for i in range(m+1)])
        E=Mat([[int(j==0)] for j in range(m+1)])
        p=G.solve(E)
        p=p/p[0,0]
        val=Q(1,r*comb(m+r,m)**2)
        assert (p.transpose()*G*p)[0,0]==val
        assert (p.transpose()*H*p)[0,0]==val*(Q(1,r)+2*sum(Q(1,r+j) for j in range(1,m+1)))
        count+=1
print('extremal moment tests',count)
