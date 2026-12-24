"""Fixed point enclosures for counts under Haar and real doubling."""
from fractions import Fraction


def estimates(limit=10**6):
    phi = list(range(limit+1))
    for p in range(2,limit+1):
        if phi[p]==p:
            for k in range(p,limit+1,p):
                phi[k] -= phi[k]//p
    scale = 1<<100
    total = even = fail = two = independent = previous = 0
    for n in range(1,limit+1):
        term = scale*phi[n]//n
        total += term
        if n%2==0:
            even += term
        prob = total//(2*(n+1))
        if n>=128:
            fail += prob
            if n<limit:
                two += (total+even)//(4*(n+2))
            if n>128:
                independent += previous*prob//scale
        previous = prob
    for name,x in [('fail',fail),('fail 7/17',Fraction(28*fail,17)),
                   ('real pair',two),('Haar pair',independent)]:
        a = int(x*10**8//scale)
        assert (x+10*limit)*10**8//scale==a
        print(name,a,'in units of 1e-8, rounded down')


if __name__=='__main__':
    estimates()
