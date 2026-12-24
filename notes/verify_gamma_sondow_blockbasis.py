from flint import fmpz_mat


def points(d,pairs):
    return fmpz_mat([[a**i*b**(d-i)*(a*b*(b-a))**d for a,b in pairs]
                     for i in range(d+1)])


def basis(d):
    length=8*d
    pairs=[(j,length-j) for j in range(1,length)]
    G=points(d,pairs)
    R,T=G.lll(transform=True)
    assert T*G==R and abs(T.det())==1
    return T


def verify(d=64,L=2048):
    T=basis(d)
    D=4*d
    pairs=[(j*j,(L-j)**2) for j in range(L+1)]
    num=L**2-2*D**2
    assert num>0
    for k in range(0,L+1,64):
        block=pairs[k:k+64]
        V=(T*points(d,block)).transpose().tolist()
        for (a,b),row in zip(block,V):
            assert max(map(abs,row))*24**d*L**2 <= num*(a+b)**D
    print('verified',d,L,abs(T.det()))


if __name__=='__main__':
    verify()
