import numpy as np
from scipy.special import exp1,expit
from scipy.optimize import milp,LinearConstraint,Bounds

def curve(y):
    t=expit(y)
    x=2*t*(np.euler_gamma-np.log(t)+exp1(y+1j*np.pi))-1
    return x,t*x

def search(d):
    y=np.r_[np.arange(-12,8,.3),-16,-25,-40,-60,-100,20]
    x,v=curve(y)
    x=np.r_[x,0]
    v=np.r_[v,1/12]
    terms=[(i,j) for j in range(d+1) for i in range(d-j+1) if i+j]
    A=np.array([x**i*v**j-(-1)**i*(j==0) for i,j in terms]).T
    ang=np.exp((np.arange(16)+.5)*2j*np.pi/16)
    R=(ang[:,None,None]*A[None,:,:]).real
    cap=np.cos(np.pi/16)+np.minimum(0,ang.real)[:,None]
    weights=np.maximum(.01,abs(1+x))
    D=np.concatenate((R,np.tile(weights[None,:,None],(16,1,1))),axis=2)
    result=milp(np.r_[np.zeros(len(terms)),-1],integrality=np.r_[np.ones(len(terms)),0],
        bounds=Bounds(np.r_[np.full(len(terms),-12),.005],np.r_[np.full(len(terms),12),.3]),
        constraints=LinearConstraint(D.reshape(-1,len(terms)+1),-np.inf,np.broadcast_to(cap,R.shape[:2]).ravel()),
        options={'time_limit':5})
    if result.x is not None:
        print(result.fun,[(key,int(round(k))) for key,k in zip(terms,result.x) if abs(k)>.1],flush=True)
    else:
        print(d,result.message,flush=True)


if __name__=='__main__':
    for degree in range(2,6):
        search(degree)
