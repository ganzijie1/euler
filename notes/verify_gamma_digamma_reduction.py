from verify_gamma_digamma_spectrum import Mat, R, primerange


def reduce(x,p):
    return int(x.p)*pow(int(x.q),-1,p)%p


def check(N):
    H=[R(0)]
    for j in range(1,2*N):
        H.append(H[-1]+R(1,j))
    F=[[R(1)]]
    count=0
    for n in range(1,N+1):
        M=Mat([[H[n+i]-2*H[i]+H[n-1-i] if i==j else R(1,j-i)
                for j in range(n)] for i in range(n)])
        f=M.charpoly().coeffs()
        F.append(f)
        for p in primerange(max(17,n//3+1),2*n+1):
            d=min(n%p,p-n%p)
            g=[reduce(x*p**(n-d),p) for x in f]
            assert g[d] and all(not x for x in g[d+1:])
            assert g[:d+1]==[g[d]*reduce(x,p)%p for x in F[d]]
            count+=1
    print(count)


if __name__=='__main__':
    check(44)
