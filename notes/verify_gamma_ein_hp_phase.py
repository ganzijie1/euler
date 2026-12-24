"""Evaluate the oscillatory integral sum and two stationary-phase approximations."""
import mpmath as mp


def check(n,k):
    mp.mp.dps = 70+2*n
    c=mp.mpf(k)/(n*n)
    r=mp.sqrt(c)
    tau=mp.sqrt(4*c-1)
    t=mp.atan(tau)
    a=mp.mpc(1,tau)/2
    w=mp.exp(-1j*t)
    def H(t):
        return mp.exp(-mp.exp(-2j*t)/2)/(mp.mpf('0.5')+1j*r*mp.sin(t))**2
    L=3j*r*mp.sin(t)/(2*a*a)+(w*w-2)/a-w**3/(3*r)
    L+=1j*(-mp.diff(H,t,2)/(2*tau*H(t))+mp.diff(H,t)/(2*tau**2*H(t))
           -1/(8*tau)-5/(24*tau**3))
    phase=n*(tau-t)+mp.sin(2*t)/2-2*t-mp.pi/4
    factor=2*mp.exp(-mp.cos(2*t)/2)/(c*mp.sqrt(2*mp.pi*tau)*n**mp.mpf('2.5')*(n*r)**n)
    approx0=mp.cos(phase)
    approx1=mp.re(mp.exp(1j*phase)*(1+L/n))
    weight=1/mp.factorial(n)
    terms=[]
    for i in range(k+1):
        j=n+i+2
        terms.append(weight*mp.hyper([1,1],[j,j],-1)/((j-1)**2))
        weight*=mp.mpf(i-k)/((i+1)*(j-1))
    value=mp.fsum(terms)/factor
    print(n,k,*[mp.nstr(x,7) for x in (value,approx0,approx1,n*n*(value-approx1))],flush=True)


for n in (16,32,64):
    for k in (n*n//2,n*n):
        check(n,k)
