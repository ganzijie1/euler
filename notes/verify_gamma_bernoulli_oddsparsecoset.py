from math import lcm, exp
from sympy import primerange, factorint
from flint import fmpz_mat,fmpq


def verify(N,w):
    assert all(i%2 and N<7*i<=7*N and abs(c)<=N**8 for i,c in w.items())
    for p in primerange(3,N+1):
        assert sum(c*factorint(i).get(p,0) for i,c in w.items())==int(p==3)
    a=sum(c*(sum(fmpq(1,j) for j in range(1,i+1))-fmpq(1,2*i)) for i,c in w.items())
    assert a.q==1
    Q=sum(fmpq(c*d,(i+j)**2) for i,c in w.items() for j,d in w.items())
    return sum(w.values()),a,Q


def search(N,scale,exact=False):
    nodes=list(range(N//7+1+(N//7)%2,N+1,2))
    ps=list(primerange(3,N+1))
    J=lcm(*range(1,N+1))
    hard=10**20
    rows=[]
    for n in nodes+[0]:
        f=factorint(n) if n else {}
        a=sum(J//j for j in range(1,n+1))-J//(2*n) if n else -J
        constraints=[a]+[f.get(p,0) for p in ps if p!=3]
        vals=[round(scale*exp(-n*j/(2*N))) if n else 0 for j in range(1,41)]
        rows.append([int(n==i) for i in nodes]+vals+[scale*N*f.get(3,0)]+[hard*t for t in constraints])
    reduced=fmpz_mat(rows).lll()
    if exact:
        base=fmpz_mat([r[:len(nodes)] for r in reduced.tolist() if not any(r[len(nodes)+41:])])
        L=lcm(*range(1,2*N+1))**2
        probes=[factorint(i).get(3,0) for i in nodes]
        gram=fmpz_mat([[L//(i+j)**2+L*100*probes[h]*probes[k]+int(i==j)*(L//N**14)
                         for k,j in enumerate(nodes)] for h,i in enumerate(nodes)])
        _,U=(base*gram*base.transpose()).lll(rep='gram',transform=True,gram='exact')
        for row in (U*base).tolist():
            t=sum(int(z)*p for z,p in zip(row,probes))
            if abs(t)==1 and max(map(abs,row))<=N**8:
                w={n:int(z)*t for n,z in zip(nodes,row) if z}
                s,a,Q=verify(N,w)
                yield Q,s,int(a),w
        return
    for row in reduced.tolist():
        t=int(row[len(nodes)+40])//(scale*N)
        if abs(t)==1 and not any(row[len(nodes)+41:]):
            w={n:int(z)*t for n,z in zip(nodes,row) if z}
            s,a,Q=verify(N,w)
            yield Q,s,int(a),w


if __name__=='__main__':
    for N in (39,51,63,75,87,99,111,123,147,171):
        sols=list(search(N,100,True))
        if sols:
            Q,s,a,w=min(sols,key=lambda t:t[0])
            print(N,s,a,float(Q),len(w),max(map(abs,w.values())),flush=True)
            if Q<1 and N<=63:
                print(w,flush=True)
