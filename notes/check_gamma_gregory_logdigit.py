from flint import nmod_poly, fmpq, fmpq_poly as Poly
from check_gamma_gregory_digit import red,series
from sympy import primerange


def table(p):
    x=nmod_poly([1],p)
    a=nmod_poly([pow(i+1,-1,p) for i in range(p-1)],p)
    inv=nmod_poly([1],p)
    k=1
    while k<p:
        k*=2
        inv=(inv*(2-(inv*a).truncate(k))).truncate(k)
    row=nmod_poly([1]*(p-1),p)
    for t in range(1,p-1):
        row=(row*inv).truncate(p-1)
        yield t,row


def verify(length):
    A=Poly([fmpq(1,i+1) for i in range(length+1)])
    T=series(Poly([1]*(length+1)),A,length+1)
    s=fmpq(0)
    vals=[]
    for i in range(1,length+1):
        s+=T[i]/i
        vals.append(s)
    count=0
    for p in primerange(19,100):
        data=dict(table(p))
        for n,v in enumerate(vals,1):
            k,a=divmod(n,p)
            u,t=divmod(k,p-1)
            if t<=6 or t+a>=p-1:
                continue
            assert red(v*(-p)**(p*u+t),p)==-int(data[t][a+t])*pow(t,-1,p)%p
            count+=1
    print('checked',count)


if __name__=='__main__':
    verify(1000)
    for p in (101,211,401,809,1601):
        b=range(p//8+1,p//4+1)
        z=[(t,a) for t,row in table(p) if t in b for a in b if not row[t+a]]
        print(p,len(b)**2,len(z),z[:4])
