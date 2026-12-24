from math import lcm,log
from flint import fmpq,fmpz_mat
from verify_gamma_million_bessel import source

def inspect(N,g):
    u=(3*N+3)//4
    D=lcm(*range(u+1,N+1))
    H=sum(fmpq(1,i) for i in range(1,u+1))
    weight=1<<((19043575*N)//10000000)
    diff=(g-2*H)*D/2
    a,b=int(diff.numer()),int(diff.denom())
    B=fmpz_mat([[b*D,2*weight*a],[0,-2*weight*b]])
    L=B.lll(delta=0.999)
    assert abs(L.det())==abs(B.det())
    v=[]
    for row in L.tolist():
        x,y=map(int,row)
        S=x//(b*D)
        T=(S*a-y//(2*weight))//b
        assert S*b*D==x and (S*a-T*b)*2*weight==y
        v.append((max(abs(x),abs(y)),S,T))
    assert abs(v[0][1]*v[1][2]-v[0][2]*v[1][1])==1
    print(N,round(log(D)/N,6),[round((log(r)-log(b*D))/N,6) for r,s,t in v], flush=True)

if __name__=='__main__':
    bits=20000
    g=fmpq(source(bits),1<<bits)
    for N in (100,200,400,800,1600,3200,6400,9600):inspect(N,g)
