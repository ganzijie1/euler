from verify_gamma_ein_double_hasse import calc,residue
from flint import fmpq_poly,fmpq

def check(d,L,p,s):
    w=fmpq_poly([0]+[fmpq((-1)**(i-1),i) for i in range(1,L+1)])
    f=calc(d,L)
    if d==3:
        w=2*(4*f-3*calc(4,L)-2*w)-1
    B=[]
    for n in range(L+1):
        N=n//p
        e,t,q=max((i+2*((N-i)//d),-i,(N-i)//d) for i in range(min(s,N)+1))
        B.append((-t,q,p*(-t+d*q)-n,n,p**e))
    B.sort()
    polys={}
    for j,(t,q,r,n,_) in enumerate(B):
        if (t,q) not in polys:
            poly=fmpq_poly([1])
            for g in [w]*t+[f]*q:
                poly=(poly*g).truncate(L+1)
            polys[t,q]=poly
        poly=polys[t,q]
        for i,(_,_,_,u,scale) in enumerate(B):
            x=0 if u+r<0 else residue(scale*poly[u+r],p)
            if i>=j:
                assert bool(x)==(i==j),(i,j,d,p,s,t,q,r,n,u)
if __name__=='__main__':
    for d,p in [(3,5),(3,7),(4,5),(4,7),(5,7),(6,7),(7,11)]:
        for s in (0,1,2,4,7,14):
            check(d,100,p,s)
        print(d,p,'OK')
