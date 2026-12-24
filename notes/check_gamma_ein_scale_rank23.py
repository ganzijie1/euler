from math import comb
from flint import nmod_mat


def check(m, p=1000000007):
    pairs = [(2 if j%2 == 0 else 3,j) for j in range(4,m+1)
             if j%2 == 0 or j%3 == 0]
    r=len(pairs)
    assert r == m//2+m//3-m//6-2
    rows=[]
    col=[1]*(m+1)
    for k in range(1,r+2):
        col=[(v*(j-k+1))%p for j,v in enumerate(col)]
        rows.append([(col[j]-col[j//a]-col[a]+col[1])%p for a,j in pairs])
    a=nmod_mat(rows[:-1],p)
    b=nmod_mat([row+[int(i==0)] for i,row in enumerate(rows)],p)
    return a.rank()==r and b.rank()==r+1


if __name__=='__main__':
    print([m for m in range(4,361) if not check(m)])
