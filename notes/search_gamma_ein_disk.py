"""Search R(u,v) with a prescribed p-integral jet and a bounded analytic T."""
import numpy as np
from fractions import Fraction as F
from math import comb
from itertools import product
rng = np.random.default_rng(817)

def find(n):
    # R = sum r_ij u^i v^j, u=-3/4, v=-1/4 at center (T=0).
    inds = [(i,j) for i in range(n+1) for j in range(4)]
    M = np.array([[comb(i,a)*comb(j,b)*(-3)**(i-a)*(-1)**(j-b)*4**(n+3-i-j+a+b)
                   if i>=a and j>=b else 0 for a,b in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]]
                  for i,j in inds], dtype=np.int64)
    digits = np.array(list(product(range(-1,2),range(-2,3),range(-2,3),range(-2,3))))
    cs = digits @ np.array([64,-16,4,-1])
    # At u=-3/4 use rows with c_i=4k_(i-1)+3k_i; last k_n=0.
    def options(k):
        good=(cs-4*k)%3==0
        newk=(cs-4*k)//3
        return np.flatnonzero(good & (abs(newk)<=26))
    transitions = {k:options(k) for k in range(-26,27)}
    last = {k:np.flatnonzero(cs==4*k) for k in range(-26,27)}
    for _ in range(18):
        A=np.zeros((30000,len(inds)),dtype=np.int64)
        A[:,0]=1
        A[:,3]=rng.choice([-2,1],len(A))
        state=(64-A[:,3])//3
        for row in range(1,n+1):
            jj=np.zeros(len(A),dtype=int)
            for k in np.unique(state):
                mask=state==k
                opts=(last if row==n else transitions)[k]
                jj[mask]=rng.choice(opts,np.sum(mask))
            A[:,4*row:4*row+4]=digits[jj]
            state=(cs[jj]-4*state)//3
        v=A@M
        keep=(v[:,0]==0)&(v[:,2]!=0)&(v[:,2]%3==0)
        _,u,w,uu,uw,ww=v.astype(float).T
        w[w==0]=1
        z=-u/w
        zz=-(uu+uw*z+ww*z*z)/w
        b=(-16*z+16/3)*7/16
        cc=(-16*zz-64*z*z+64/9)*49/256+.75*b
        keep &= b*b/2+abs(cc)<2.00001
        for a,(_,u,w,uu,uw,ww) in zip(A[keep],v[keep]):
            y1=-F(int(u),int(w))
            y2=-(int(uu)+int(uw)*y1+int(ww)*y1*y1)/int(w)
            # T=1/v-3/u
            t1=-16*y1+F(16,3)
            t2=-16*y2-64*y1*y1+F(64,9)
            if t1.denominator%3==0 or t2.denominator%3==0:
                continue
            B=t1*F(7,16)
            C=t2*F(49,256)+B*F(3,4)
            if B*B/2+abs(C)<=2:
                print(n,dict((k,int(t)) for k,t in zip(inds,a) if t),B,C,flush=True)
                return True

if __name__=="__main__":
    for degree in range(13,20):
        if find(degree):
            break
