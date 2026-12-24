from math import gcd,comb
from fractions import Fraction as F
from flint import nmod_mat
def rank_test(p,t):
    cols=[]
    for i in range(1,p):
        C=[]
        for j in range(5):
            row=[]
            for m in range(1,t+1):
                u=sum((((F(i,p)+F(a,m))%1)-F(i,p))**j for a in range(m) if gcd(a,m)==1)
                row.append(int(u.numerator)*pow(int(u.denominator),-1,p)%p)
            C.append(row)
        idx=[]
        for j in range(5):
            if nmod_mat([C[r] for r in idx+[j]],p).rank()>len(idx):idx.append(j)
        assert len(idx)==t
        assert idx==([0,1,2,4] if t==4 and not (3*i<p<4*i or 4*i<3*p and 3*i>2*p) else list(range(t)))
        cols.extend((i,j) for j in idx)
    g=sum(j==3 for _,j in cols)
    for J in [1,p//10+1,p//2]:
        M=nmod_mat([[comb(h,j)*pow(i,h-j,p)%p for i,j in cols] for h in range(J,J+len(cols)+g)],p)
        assert M.rank()==len(cols)
if __name__=='__main__':
    for p in range(11,128):
        if any(p%j==0 for j in range(2,p)):continue
        for t in [3,4]:rank_test(p,t)
        print(p,flush=True)
