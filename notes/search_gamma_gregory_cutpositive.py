from check_gamma_gregory_lens import curve
import numpy as np
from scipy.optimize import milp,Bounds,LinearConstraint


def search(d,A,B,limit=500):
    y=np.r_[-400,-80,-45,-25,-15,np.arange(-12,11,.16),15,25]
    x,v=curve(y)
    t=1/(1+np.exp(-y))
    polys=[]
    tags=[]
    for i in range(1,d):
        for j in range(d-i):
            polys.append((v-x)*x**i*v**j)
            tags.append((i,j))
    for j in range(d-1):
        polys.append((v-x)*(12*v-1)*v**j)
        tags.append((0,j))
    mat=np.column_stack([p.imag/x.imag for p in polys])
    vec=A+12*B*(1-t)
    opt=milp(np.r_[np.zeros(len(tags)),-1],integrality=np.r_[np.ones(len(tags)),0],
        bounds=Bounds(np.r_[np.full(len(tags),-limit),.00001],np.r_[np.full(len(tags),limit),.5]),
        constraints=LinearConstraint(np.column_stack([mat,-np.ones(len(x))]),-vec,np.inf),
        options={'time_limit':5,'mip_rel_gap':.3})
    print(d,A,B,opt.message,flush=True)
    if opt.x is not None:
        print(-opt.fun,[(tag,int(round(val))) for tag,val in zip(tags,opt.x) if abs(val)>.1],flush=True)


if __name__=='__main__':
    for d in range(2,7):
        search(d,7,-1)
