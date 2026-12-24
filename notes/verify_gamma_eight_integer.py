from flint import fmpz_mat, fmpq_mat, fmpq as F
from math import lcm
def P(n): return 97*n+35*n**3
def Q(n):return P(2*n)-P(n)
def solve(k):
 M=2**k
 T=(M+k-1)//k
 L=lcm(*range(1,2*M+1))
 D=576*L*L
 C=[0]
 H=H2=0
 for n in range(1,2*M+1):
    H+=D//n
    B=H2+D//n+D//(2*n*n)
    C.append(H-D//(2*n)-P(n)*(B//288)+D//(32*n*n)-35*D//1728)
    H2+=D//(n*n)
 I=range(T,M+1)
 mat=fmpz_mat([[1,Q(n),C[n]-C[2*n]] for n in I]+[[-k-1,-P(2*M),C[2*M]],[0,0,-D]])
 _,U=mat.hnf(transform=True)
 B=fmpz_mat(U.tolist()[3:]).lll()
 x=F(M**6*3,4)
 v=[x*(k+1)/(4*len(I)) for n in I]
 r=(x*P(2*M)-sum(b*Q(n) for b,n in zip(v,I))-Q(T)*x*(k+1)*3/4)/(Q(M)-Q(T))
 v[-1]+=r
 v[0]+=x*(k+1)*3/4-r
 a=(sum(b*(C[n]-C[2*n]) for b,n in zip(v,I))+C[2*M]*x)/D
 b=fmpq_mat(B)
 t=b.transpose()
 coeff=(b*t).solve(b*fmpq_mat([[e] for e in v+[x,a]]))
 result=fmpz_mat([[int((e+F(1,2)).floor()) for e in coeff.entries()]])*B
 assert (result*mat).is_zero()
 *w,s,a=map(int,result.entries())
 assert min(w)>=0 and M**2<=s<=M**6
 assert sum(w)==s*(k+1)
 assert sum(u*Q(n) for n,u in zip(I,w))==s*P(2*M)
 assert sum(u*(C[n]-C[2*n]) for n,u in zip(I,w))+s*C[2*M]==D*a
 print(k,s,a,min(w),max(w),flush=True)
 return w,s,a
if __name__=='__main__':
 import sys
 for k in range(3,8):
    w,s,a=solve(k)
    if '--vectors' in sys.argv:
        print(w)
