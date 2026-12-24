from verify_gamma_dickmanpairmixedtriple import Q, mp, close, odd, dot, factorial, comb, pair
def solve(k,reduce=None):
    a=2*k
    M=16*k+1
    mp.mp.dps=2*len(str(factorial(M)))+50
    target=Q(mp.nstr(mp.e*mp.e1(1)-1,mp.mp.dps-10))
    base=sum((-1)**j*factorial(j) for j in range(1,a))%factorial(a)
    F=odd(factorial(M-1))
    A=odd(factorial(a))
    N=F*A
    L=1<<(M.bit_length()-1)
    T=1
    B=L*(factorial(a)//odd(factorial(a)))
    data=[]
    r=[4]
    u=[0]
    for b,c,h in [(1,1,1),(2,-2,0),(4,1,0)]:
        P,R=pair(b,M)
        t=1
        alpha=0
        inv=pow(-b,-1,N)
        for j in range(1,M+a+1):
            t=t*j*inv%N
            alpha=(alpha+t)%N
        r.append(c*(4//b)*alpha%N)
        u.append(h*(base-target)*F/B)
        data.append((b,c,h,P,R))
    err=close([r]+[[int(i==j)*N for j in range(4)] for i in range(1,4)],u)
    z=Q(err[0]*B,F)
    U=Q(0)
    H=[Q(0)]
    for i in range(1,M+1):
        H.append(H[-1]+Q(1,i))
    height=0
    sums=[]
    for i,(b,c,h,P,R) in enumerate(data,1):
        X=(c*z+h*T)/b
        Y=Q(err[i]*B,F)+h*target
        w=[0]*(M+1)
        x,y=X,Y
        for d in range(M,a+1,-1):
            m=d-1 if b==1 else odd(d-1)
            t=x*factorial(d-1)
            assert t.denominator==1
            w[d]=int(t)%m if b==1 else L*(int(t)*pow(L*b**(d-1),-1,m)%m)
            x-=w[d]*P[d]
            y-=w[d]*R[d]
        w[a]=P[a+1]*y-R[a+1]*x
        w[a+1]=R[a]*x-P[a]*y
        assert all(t.denominator==1 for t in w)
        w=list(map(int,w))
        residual=list(map(Q,w))
        residual[a]-=P[a+1]*Y-R[a+1]*X
        residual[a+1]-=R[a]*X-P[a]*Y
        for d in range(a+1,M):
            t=residual[d-1]/d
            residual[d-1]-=t*d
            residual[d]+=t*(2*d+b)
            residual[d+1]-=t*d
            step=round(t)
            w[d-1]-=step*d
            w[d]+=step*(2*d+b)
            w[d+1]-=step*d
        assert not any(residual)
        assert dot(w,P)==X and dot(w,R)==Y
        height=max(height,max(map(abs,w)))
        sums.append(X*b)
        Avals=[Q(1),Q(1-b)]
        for d in range(1,M):
            correction=Q(b**d*(d*d+(1-2*b)*d-b),factorial(d+1))
            Avals.append(((2*d+b)*Avals[-1]+correction)/d-Avals[-2])
        for d in [a,M]:
            assert Avals[d]==1+sum(Q(comb(d,j)*b**j,factorial(j-1))*(H[d-j]-2*H[j]+Q(1,j)) for j in range(1,d+1))
        U+=dot(w,Avals)
        if b==1:
            first=w,Avals,P,R,X,Y
    assert sum(sums)==T and dot(sums,[0,1,2])==0
    fact=factorial(M)
    assert (U*fact).denominator==1
    original,Avals,P,R,X,Y=first
    peak=height
    for shift in [-fact//factorial(k)//2,0,fact//factorial(k)//2]:
        num=int(mp.nint(mp.euler*fact))+shift
        diff=-Q(num,fact)-U
        w=original[:]
        changes=[0]*(M+1)
        def adjust(d,j):
            changes[d]+=j
            w[d-1]+=j*d
            w[d]-=j*(2*d+1)
            w[d+1]+=j*d
        def f(d):
            return d*d-d-1
        for d in range(k+1,M-2):
            g=Q(f(d),factorial(d+1))
            j=round(diff/g)
            adjust(d,j)
            diff-=j*g
        N=diff*fact
        assert N.denominator==1
        x=int(N)*pow(M*f(M-2),-1,f(M-1))%f(M-1)
        y=(int(N)-x*M*f(M-2))//f(M-1)
        adjust(M-2,x)
        adjust(M-1,y)
        if reduce:
            w=original[:]
            for d,j in enumerate(reduce(changes,k,M)):
                if j:
                    adjust(d,j)
        assert dot(w,P)==X and dot(w,R)==Y
        assert (U+dot(w,Avals)-dot(original,Avals))*fact==-num
        peak=max(peak,max(map(abs,w)))
    print(k,M,height,peak,mp.nstr(mp.mpf(U.numerator)/U.denominator+mp.euler,5))
if __name__=='__main__':
    for k in [3,4,6,8,12,16]:
        solve(k)
