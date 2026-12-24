from flint import nmod_mat
from sympy import factorint
from math import gcd


def verify(n):
    factors=factorint(n)
    thresholds=n
    kernel=[1]*n
    for q,k in factors.items():
        thresholds=thresholds//q*(q-2 if k==1 else q-1)
        power=q**k
        for i in range(n):
            if i%power==0:
                kernel[i]*=(q-2 if k==1 else (q-1)**2*q**(k-2))
            elif i%(power//q)==0:
                kernel[i]*=(-1 if k==1 else -(q-1)*q**(k-2))
            else:
                kernel[i]=0
    reps=[a for a in range(1,(thresholds+1)//2) if gcd(a,n)==1]
    if not reps:
        return 0
    for sign in (-1,1):
        gram=[[kernel[(i-j)%n]+sign*kernel[(i+j)%n] for j in reps] for i in reps]
        assert nmod_mat(gram,1000000007).rank()==len(reps),(n,sign)
    return 2


if __name__=='__main__':
    ns=list(range(3,241))+[315,385,420,525,630,945,1155,1260,2310]
    print(sum(verify(n) for n in ns if n%4!=2))
