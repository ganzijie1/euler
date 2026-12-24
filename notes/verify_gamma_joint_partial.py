from check_gamma_ein_prime_jets import ein,Poly,Q,comb

def powers(u,n,k):
    arr=[Poly([1])]
    for i in range(k):
        arr.append((arr[-1]*u).truncate(n))
    return arr

def test(d,b,p):
    a=5
    c=4
    n=(3*b+1)*p
    E,F,G=(ein(j,n) for j in [d,b,b+1])
    R=E-E.truncate(d*p)
    y=E+2*F-Q(4,7)
    z=2*E-F+G+Q(1,3)
    A,B=powers(y,n,a),powers(z,n,c)
    C,D=powers(y-R,n,a),powers(z-2*R,n,c)
    T=powers(-R,n,a+c)
    count=0
    for u in range(3):
        trunc=Poly([])
        for i in range(a+1):
            for j in range(c+1):
                if i+j<u or i+j-u>6:
                    continue
                k=i+j-u
                trunc+=comb(a,i)*comb(c,j)*comb(i+j,u)*2**j*((T[k]*A[a-i]*B[c-j]).truncate(n))
        direct=Poly([])
        for i in range(u+1):
            direct+=comb(a,i)*comb(c,u-i)*2**(u-i)*(C[a-i]*D[c-u+i]).truncate(n)
        assert trunc==direct
        for t in range(4):
            small=Poly([])
            for i in range(u+1):
                for j in range(t+1):
                    if t-j>c-u+i:
                        continue
                    v=comb(a,i)*comb(c,u-i)*2**(u-i)*comb(a-i,j)*comb(c-u+i,t-j)*2**j*(-1)**(t-j)
                    small+=v*A[a-i-j].truncate(p)*B[c-u+i-t+j].truncate(p)
            for h in range(p):
                x=trunc[b*p*t+h]*p**(2*t)-(-1)**t*small[h]
                assert x.q%p and x.p%p==0
                count+=1
    return count
print(sum(test(d,b,p) for d,b in [(3,5),(24,47),(34,46)] for p in (5,11,13)))
