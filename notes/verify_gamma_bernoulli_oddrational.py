from math import log
from flint import fmpq_mat, fmpq, arb, ctx
from sympy import factorint, primerange


def gram(N, first=False, third=False, fifth=False):
    nodes=list(range(N//7+1+(N//7)%2,N+1,2))
    assert nodes[0]%2 and nodes[-1]==N
    fs=[factorint(l) for l in nodes]
    v=[[f.get(p,0) for f in fs] for p in primerange(3,N+1)]
    if fifth:
        assert third
        probe5=v.pop(1)
    if third:
        assert not first
        probe=v.pop(0)
    rref,rank=fmpq_mat(v).rref()
    vals=rref.tolist()[:rank]
    H=fmpq(0)
    ff=[]
    for l in range(1,N+1):
        H+=fmpq(1,l)
        if l in nodes:
            ff.append(H-fmpq(1,2*l))
    M=fmpq_mat([[1]*len(nodes),ff]+([nodes] if first else [])+([probe] if third else [])+([probe5] if fifth else [])+vals)
    assert M.rank()==rank+2+int(first)+int(third)+int(fifth)
    G=fmpq_mat([[fmpq(1,(l+j)**2) for l in nodes] for j in nodes])
    inv=(M*G.solve(M.transpose())).inv()
    if first or third:
        return inv
    a,b,c=inv[0,0],inv[0,1],inv[1,1]
    small=a-b*b/c
    center=-b/c
    assert small>0 and c>0
    return center,small,c


if __name__=='__main__':
    ctx.prec=256
    for n in (27,39,51,63,75,87,99,111,123,147):
        y,h,c=gram(n)
        d=float(arb(y)-arb.const_euler())
        print(n,round(d*n*n/log(n),6),round(float(h)*n**4/log(n)**2,5),
              round(float(c),5),int(y.q).bit_length(),flush=True)
