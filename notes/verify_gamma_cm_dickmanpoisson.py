import mpmath as mp
from math import comb
mp.mp.dps=85
count=0
for m in range(1,5):
    for n in [1,2,4,8]:
        M=m*n
        b=[(-1)**M*sum((-1)**h*comb(j,h)*comb(n+h,n)**m for h in range(j+1)) for j in range(M+1)]
        for w in [mp.mpf(1)/n**m,mp.mpf('0.01'),mp.mpf(2)]:
            D=sum(b[j]*(-w)**j/mp.factorial(j) for j in range(M+1))
            N=sum((-1)**(l+1)*w**l*b[j]*mp.factorial(j-l-1)/mp.factorial(j) for j in range(M+1) for l in range(j))
            h=[mp.mpf(0)]
            for j in range(1,210):
                h.append(h[-1]+mp.mpf(1)/j)
            v=[comb(n+l,n)**m*w**l/mp.factorial(l) for l in range(200)]
            avg=sum(a*(m*h[n+l]-(m+1)*h[l]) for l,a in enumerate(v))/sum(v)
            assert abs(N/D-mp.exp(w)*(mp.e1(w)+mp.euler+mp.log(w)+avg))<mp.mpf('1e-63')
            count+=1
print('poisson checks',count)
