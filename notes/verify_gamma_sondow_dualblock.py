from sympy import Matrix, Rational as Q, Symbol, binomial, harmonic, factor


def solve(d):
    s=Symbol('s')
    polys=[(s-1)**3]+[(s-1)**j for j in range(4,d+1)]
    rows=[]
    for x,c in [(Q(1,2),1),(Q(1,4),Q(1,2))]:
        for i in range(d-1):
            row=[sum(binomial(k,i-j)*(x-1)**(k-i+j)*c*(-1)**(j+1)/(j*x**j)
                     for j in range(1,i+1)) for k in range(3,d+1)]
            row.extend(-binomial(k,i)*x**(k-i) for k in range(d+1))
            rows.append(row)
    M=Matrix(rows)
    H=M[:,1:]
    print('det',d,factor(H.det()))
    sol=H.inv()*(-M[:,0])
    A=(polys[0]+sum(a*f for a,f in zip(sol,polys[1:]))).expand()
    return sum(A.coeff(s,j)*harmonic(j+2) for j in range(d+1))


if __name__=='__main__':
    from verify_gamma_sondow_dual import weights
    C=factor(solve(6)-solve(5))
    print(C)
    for p in (11,13,17,23,29):
        d=weights(2*p)
        val=int(C.p)*pow(int(C.q),-1,p)%p
        for j in range(2*p+1,4*p-2):
            v=sum((-1)**(3-i)*int(binomial(3,i))*(d[2*(j+i)]-d[j+i])
                  for i in range(4))*p**5
            assert int(v.p)*pow(int(v.q),-1,p)%p==7*val%p
        print(p,val,'ok')
