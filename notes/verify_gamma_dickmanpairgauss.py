import mpmath as mp
import numpy as np
from scipy.special import gamma, kv, iv
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import quad

def constants(c):
    def f(y,alpha):
        return 4*y**(2*c-1)*kv(alpha,2*y)/iv(alpha,2*y)
    return np.array([c/2*gamma(3-c)*quad(f,0,22,args=(alpha,),epsabs=1.e-10)[0] for alpha in (c-2,c-1)])

def check(q,m):
    mp.mp.dps=2*m+50
    q=mp.mpf(q)
    c=2/(3-2*q)
    moments=[mp.factorial(k+2)*c/(2*(k+c)) for k in range(-1,2*m+1)]
    values=[]
    for r in (0,1):
        row=moments[r:]
        last=[mp.mpf(0)]*len(row)
        diag=[]
        off=[]
        prev=mp.mpf(1)
        for i in range(m):
            a=row[i+1]/row[i]-sum(diag)
            d=0 if i==0 else row[i]/prev
            prev=row[i]
            assert prev>0
            diag.append(a)
            off.append(mp.sqrt(d))
            row,last=[row[j+1]-a*row[j]-d*last[j] for j in range(len(row)-1)],row
        x,v=eigh_tridiagonal(np.array(diag,float),np.array(off[1:],float))
        est=float(moments[r])*np.dot(v[0]**2,x**(1-r)*np.log(x))
        values.append((2*r-1)*(est-float(q-mp.euler))*m**float(c))
    return np.array(values)

for q in ('0.57722','0.75','0.95'):
    ref=constants(2/(3-2*float(q)))
    print(q,ref)
    for m in (12,24,48,96):
        ratio=check(q,m)/ref
        print(m,ratio)
        assert min(ratio)>0
    assert max(abs(ratio-1))<0.2
