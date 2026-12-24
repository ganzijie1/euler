from itertools import product
import numpy as np
from scipy.optimize import linprog

def search():
    a,b = 3-8**0.5,3+8**0.5
    grid=(np.arange(2500)+.5)/2500
    x = np.r_[a*grid,a+(b-a)*grid]
    def factor(poly):
        return np.log(np.maximum(1e-30,abs(np.polynomial.polynomial.polyval(x,poly))))
    polys = [(0,1),(1,-6,1)]
    for r in range(1,13):
        polys.append((1,-r))
        for s in range(-10,13):
            if s and (1,-r,s) not in polys:
                polys.append((1,-r,s))
    for k in range(20):
        matrix=np.stack([factor(p) for p in polys],1)
        lower=np.r_[np.ones(2500),np.zeros(2500)]
        upper=1-lower
        result=linprog(np.r_[np.zeros(len(polys)),1],np.c_[matrix,-upper],-lower,method='highs')
        print(result.fun,[(p,round(w,6)) for p,w in zip(polys,result.x) if w>1e-8])
        score=-result.ineqlin.marginals
        active=score>1e-9
        def improve():
            y=x[active]
            costs=score[active]
            for r,s in product(range(-15,1),range(-15,25)):
                for t in range(-12,13):
                    if not t:
                        continue
                    z=abs(1+y*(r+y*(s+y*t)))
                    yield costs@np.log(np.maximum(1e-30,z)),(1,r,s,t)
        new=sorted(improve())[:10]
        if new[0][0]>-1e-7:
            break
        polys.extend(p for v,p in new if v<-1e-7)

if __name__=='__main__':
    search()
