import mpmath as m

for n in (2, 4, 8, 16, 32, 48):
    m.mp.dps = 3*n+40
    T = m.zeros(n)
    A = m.zeros(n)
    for i in range(n):
        T[i,i] = 2*i+1
        A[i,i] = m.harmonic(i)
        if i:
            T[i-1,i] = T[i,i-1] = -i
        for j in range(i):
            A[i,j] = A[j,i] = -m.mpf(1)/(i-j)
    x, U = m.eigsy(T)
    D = U*m.diag([m.log(t) for t in x])*U.T-A+m.euler*m.eye(n)
    assert abs(sum(D[i,i] for i in range(n))-m.loggamma(n+1)
               +n*(m.harmonic(n)-1-m.euler)) < m.mpf('1e-30')
    L = m.cholesky(D)
    cost = -2*sum(m.log(L[i,i]) for i in range(n))/n**2
    print(n, m.nstr(cost,12))
print('limit', m.nstr((14*m.zeta(3)-4)/m.pi**2,12))
