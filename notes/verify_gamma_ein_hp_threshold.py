"""Find first violation of K_n(c)<n^-3 by integer arithmetic."""
from flint import fmpz, fmpq, fmpz_mat
from verify_gamma_ein_hp_minima import shortest

def min2(A,B,D):
    # Project onto (x,z) when |B| >= |A|+D.
    assert abs(B)>=abs(A)+D
    B=abs(B)
    g=D.gcd(B)
    r=B//g
    t=(-A*pow(D//g,-1,r))%r if r!=1 else 0
    U=fmpz_mat([[g,t],[0,r]]).lll().tolist()
    a,b=U[0]
    c,d=U[1]
    assert abs(a*d-b*c)==B
    assert (A*a+D*b)%B==0 and (A*c+D*d)%B==0
    while True:
        if c*c+d*d<a*a+b*b:
            a,b,c,d=c,d,a,b
        r=a*a+b*b
        s=a*c+b*d
        if 2*abs(s)<=r:
            break
        q=(2*s+r)//(2*r)
        c,d=c-q*a,d-q*b
    return min(max(abs(a*i+c*j),abs(b*i+d*j)) for i,j in [(1,0),(0,1),(1,1),(1,-1)])

def check():
    c=fmpq(5772156649,10**10)
    u,v=-c,1-2*c
    r,q=fmpz(1),fmpz(2)
    cases=0
    prev=1-c*2
    Vold=-c+1
    H=fmpq(1)
    for n in range(2,10001):
        V=n*n*v+1
        r,q=q,2*n*q-(n-1)**2*r
        u,v=v,2*n*v-(n-1)**2*u-fmpq(n-2,n)
        D=v.q*V.q//v.q.gcd(V.q)
        H+=fmpq(1,n)
        assert D==(2*H-c).q
        assert V==n*n*prev+1 and v==2*n*prev-Vold+fmpq(2,n)
        prev,Vold=v,V
        A,B=(D*v).p,(D*V).p
        if abs(B)<abs(A)+D or n<40:
            h=max(map(abs,shortest(int(A),int(B),int(D))))
            if abs(B)>=abs(A)+D:
                assert h==min2(A,B,D)
        elif n*n*abs(B)<D*q:
            continue
        else:
            cases+=1
            if cases==1:
                print("First undecided by square bound",n)
            h=min2(A,B,D)
        if n*n*h*h>=D*q:
            print("First failure",n,"floor(10^6 n^3 K)",10**6*n*n*h*h//(D*q),"explicit large lattices",cases)
            return
    print("No failure through 10000")

if __name__=="__main__":
    check()
