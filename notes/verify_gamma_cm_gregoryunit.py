from verify_gamma_cm_gregoryterminal import data,fmpq
def unit(N,d):
    n=N-1
    T,D,b=data(N)
    r=n-d
    target=fmpq(1,D[r])
    c=[]
    rem=target
    for j in range(r,n):
        u=int(T[j]*D[j])
        v=int(rem*D[j])
        a=v*pow(u,-1,b[j])%b[j]
        if 2*a>b[j]:a-=b[j]
        rem-=a*T[j]
        c.append(a)
        assert D[j+1]%int(rem.denominator)==0
    assert (n*rem).denominator==1
    c.append(int(n*rem))
    assert sum(x*y for x,y in zip(c,T[r:]))==target
    print(N,d,D[r].bit_length(),max(map(abs,c)),max(b[r:]),sum(a!=0 for a in c),flush=True)
if __name__=='__main__':
    for N in (120,240,480,720,1024,2048):
        unit(N,N//12)
