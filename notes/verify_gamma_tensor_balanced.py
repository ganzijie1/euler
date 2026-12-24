"""Exact rational balanced approximants, with numerical error diagnostics."""
from fractions import Fraction as F
from math import comb,log,factorial,lcm
import mpmath as mp

def moments(k,d):
    n=2**k
    w=[k]*n
    for i in range(1,n):
        j=(n+i-1)//i
        w[i*j-n]-=j
    entries=[(l,n*n//l,v) for l,v in enumerate(w,n) if v]
    a=[1]*len(entries)
    b=a[:]
    for j in range(1,d+1):
        s=comb(n+j-1,j)**2
        for t,(u,v,c) in enumerate(entries):
            diff=a[t]*(u+j-1)//u
            a[t]=a[t]*(u+j-1)//j
            b[t]=b[t]*(v+j-1)//j
            s+=c*diff*b[t]
        yield factorial(j)*s*F(comb(n+j-1,j)**(k-1),comb(2*n-1,j)**k)
def run(k,d):
    with mp.workdps(5*d+30):
        T=list(moments(k,d))
        for r in [d-1,d]:
            ans=sum((1+(-1)**j*comb(r,j)*T[j-1])/j for j in range(1,r+1))
            E=mp.mpf(ans.numerator)/ans.denominator-mp.euler
            common=lcm(*(j*T[j-1].denominator for j in range(1,r+1)))
            assert common%ans.denominator==0
            print(k,r,int(mp.sign(E)),round(float(-mp.log(abs(E))),4),round(log(ans.denominator),4),round(log(common//ans.denominator),4),flush=True)
if __name__=='__main__':
    for k in range(8,15):
        run(k,2**k//(12*k))

