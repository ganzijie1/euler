from flint import fmpz_mat
from math import factorial,lcm,prod,comb
from itertools import combinations
from sympy import primerange
volume_checks=0
def vand(v):
    return prod(y-x for x,y in combinations(v,2))
cnt=0
for d in range(1,6):
    for L in range(d,41):
        D=lcm(*range(1,L+1))
        F=factorial(L)
        C=D**(3*d)*vand([0]+list(range(L-d+1,L+1)))*vand(range(d))*F//factorial(L-d+1)
        V=[[sum((-1)**(j-1)*i**j*(F*D**d//(factorial(j)*j**k)) for j in range(1,L+1))
               for k in range(1,d+1)] for i in range(1,L+1)]
        M=fmpz_mat(V).hnf()
        inv=fmpz_mat(M.tolist()[:d]).inv()
        assert all(C*D**d%int(x.denominator)==0 for x in inv.entries())
        det=abs(int(fmpz_mat(M.tolist()[:d]).det()))
        for p in primerange(2,L+1):
            m,r=divmod(L,p)
            if p*p<=4*L or r<d or p<=m+3*d+1:
                continue
            e=d*(m+d)-d*m-sum(max(d-2*i,0) for i in range(m))
            assert det%p**e==0 and det%p**(e+1)!=0
            volume_checks+=1
        B=fmpz_mat([[sum((-1)**(j-i)*comb(j,i)*V[i-1][k] for i in range(1,j+1))
                    for k in range(d)] for j in range(1,L+1)])
        rows=B.tolist()[-d:]
        assert fmpz_mat(rows).det()!=0
        for j in range(L-d,0,-1):
            m=D**(3*d+1)*j**(d+1)*prod(j-i for i in range(L-d+1,L+1))
            inv=fmpz_mat(rows).inv()
            assert all(int(x.denominator)==1 for x in (fmpz_mat([B.tolist()[j-1]])*m*inv).entries())
            rows=fmpz_mat([B.tolist()[j-1]]+rows).hnf().tolist()[:d]
        cnt+=1
print('checked',cnt,'lattices')
print('volume checks',volume_checks)
