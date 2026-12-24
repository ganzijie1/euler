from verify_gamma_prevost_lift import win, exp_rational, Fraction
from flint import fmpz_mat
from math import log

def bounds(N):
 I,D,A=win(N)
 H=A.transpose()*A
 idx=[next(i for i,b in enumerate(r) if b) for r in H.rref()[0].tolist() if any(r)]
 assert idx[-2:]==[A.ncols()-2,A.ncols()-1]
 rows=H.tolist()
 M=fmpz_mat([[rows[i][j] for i in idx] for j in idx])
 m=M.nrows()
 Z=fmpz_mat([[int(i==j) for j in (m-2,m-1)] for i in range(m)])
 G=Z.transpose()*M.solve(Z)
 a,b,_,c=G.entries()
 denom=int(a.denom()*b.denom()*c.denom())
 a,b,c=(int(x*denom) for x in (a,b,c))
 assert a*c>b*b
 while True:
    if a>c:a,c=c,a
    k=(2*b+a)//(2*a)
    if k==0:break
    c,b=c-2*k*b+k*k*a,b-k*a
 assert a<=c and abs(2*b)<=a
 lo,hi=exp_rational(Fraction(313,1000))
 ok=Fraction(c,denom)<lo**(2*N)
 assert ok or Fraction(c,denom)>hi**(2*N)
 print(N,len(I),round((log(a)-log(denom))/(2*N),6),round((log(c)-log(denom))/(2*N),6),ok,flush=True)
if __name__=='__main__':
 import sys
 for N in (list(map(int,sys.argv[1:])) or [28,32,36,40,44,48,52,60,80,100,128,256]):bounds(N)
