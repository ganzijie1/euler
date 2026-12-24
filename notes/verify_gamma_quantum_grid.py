from verify_gamma_quantum_stair import *
from sympy import eye,zeros
def down(x,y):
    return Matrix([[y+x+2,-1,0],[0,y+x+2,-1],[-y+x**2+x-1,2*y+3,-1]])
def grid(a,b):
    seq=[]
    X=eye(3)
    for i in range(a):
        Y=X
        for t in range(b):
            seq.append(Y)
            Y=(Y*down(j+i,h-t-1)).applyfunc(cancel)
        X=(X*up.subs(j,j+i)).applyfunc(cancel)
    return Matrix.hstack(*seq)
def linear(G):
    forms=[{(i,u):cc for i,z in enumerate(G[:,col]) for u,cc in SPoly(z*mul,j,h).terms() if cc} for col in range(G.cols) for mul in [1,j,h]]
    keys=set().union(*forms)
    ns=Matrix([[d.get(k,0) for d in forms] for k in keys]).nullspace()
    V=Matrix.hstack(*[Matrix(G.cols,3,t)*Matrix([1,j,h]) for t in ns]) if ns else zeros(G.cols,0)
    cols=V.subs({j:45,h:30}).rref()[1]
    print(G.shape,len(ns),len(cols),G.cols-3-len(cols),flush=True)
    return V[:,cols]
if __name__=='__main__':
    up=step(0)
    assert (step(1)*down(j+1,h)-up).applyfunc(cancel)==zeros(3)
    for a in range(1,5):
        for b in range(1,5):
            V=linear(grid(a,b))
            if len(V)>0 and a*b<=4:
                print(V)

