from verify_gamma_eight_local import local
def log7(n,m):
    D=7**m
    z=pow(n,6,D)-1
    y=0
    for k in range(1,2*m+1):
        j=k
        a=1
        while j%7==0:
            j//=7
            a*=7
        y-=(-z)**k//a*pow(6*j,-1,D)
    return y%D

def test(h,m):
    D=7**m
    W=local(h,m,True)
    assert sum(W)%D==1
    z=v=t=0
    for i,w in enumerate(W):
        if not i:continue
        n=i
        z+=(97*n+35*n**3)*w
        while n%7==0:
            v+=w
            n//=7
        t+=log7(n,m)*w
    assert v%7==h%7
    return [v%D,z*pow(288,-1,D)%D,t%D]

def limit343(delta=0):
    # Read one full period from each side using q=7^4.
    W=local(4,2,True,delta)
    def weight(n,q):
        if n<=q:
            return W[1+(n-1)%686]
        return W[2402+(n-q-1)%686]
    def residue(h):
        q=7**h
        total=0
        for j in range(h):
            length=7**(h-j)
            for side in range(2):
                for t in range(1,min(length,687)):
                    r=side*length+t
                    if r%7==0:continue
                    count=1+(length-1-t)//686
                    total+=count*weight(r*7**j,q)*log7(r,3)
        return total%343
    assert [residue(h) for h in range(7,10)]==[(161-7*delta)%343]*3
    A=sum(log7(i,4) for i in range(1,49) if i%7)
    assert A%2401==1470
    print('tau',residue(7),'normalized unit average',(-7*(A//49)*pow(6,-1,343))%343)

if __name__=='__main__':
    for delta in range(0,49,7):
        limit343(delta)
    for h in range(1,6):
        print(h,test(h,7))
