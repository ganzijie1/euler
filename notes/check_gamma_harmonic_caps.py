from check_gamma_harmonic_transfer import harmonic, solve


def chain(y,J):
    a,b=int(y.floor()),1
    c,d=a+1,1
    out=[]
    while True:
        if b+d>J:
            assert b*c-a*d==1 and a<=b*y and c>d*y
            out.append(((b,d),(a,c)))
        if b+d>2*J:
            return out
        if y*(b+d)>=a+c:
            a,b=a+c,b+d
        else:
            c,d=a+c,b+d


def caps(J):
    u=2*harmonic(J)-harmonic(J*J)
    v=harmonic(2*J)-harmonic(J)
    X,Y=chain(u+v,J),chain(u+2*v,J)
    best=0
    pairs=set()
    for U,A in X:
        for V,C in Y:
            M,q,(i,j,k,l)=solve(U,V)
            best=max(best,M)
            p1=C[0]*i+C[1]*k-2*q*A[0]
            p2=C[0]*j+C[1]*l-2*q*A[1]
            assert p1%U[0]==0 and p1*U[1]==p2*U[0]
            pairs.add((p1//U[0],q))
    assert 12*best**2>=J**2 or len(pairs)==1
    return J,len(X),len(Y),best,len(pairs)


if __name__=='__main__':
    for k in range(1,11):
        print(*caps(2**k),flush=True)
