from verify_gamma_ein_greedy import greedy
from math import comb
import sys
N=int(sys.argv[1]) if len(sys.argv)>1 else 1100
a,f=greedy(N)
# If A(T)/D - T(1-W)/D is even under T -> -T/(1+T)
# then c(T) satisfies c(S)=c(T)
c=[0]
for i in range(1,N+1):
    c.append(a[i]-c[-1])
for i in range(1,N+1):
    c[i]-=(-1)**(i-1)
    if i>=3:
        c[i]+=(-1)**(i-3)*(i-2)
for n in range(1,N+1):
    b=0
    t=1
    for j in range(1,n+1):
        b+=c[j]*t
        t=t*(n-j)//j
    diff=b*(-1)**n-c[n]
    if diff:
        print('first mismatch',n,diff)
        break
else:
    print('through',N)
