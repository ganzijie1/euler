"""Independent exact test of the bounded disk example."""
from sympy import Rational as Q, symbols, cancel, Poly
x = symbols("x")
u = (4*x-3)/(4-3*x)
B = Q(514886764,578128727)
C = Q(12454162635529825057014083,193229597628827766129376583)
assert B+C < 1 and B>0 and C>0 and B.q%3 and C.q%3
rows = [(1,0,0,-2),(1,-2,-2,0),(-1,-2,1,-1),(1,1,-2,-2),
        (0,-2,1,1),(-1,1,1,-2),(1,-2,-2,-2),(0,-1,-1,2),
        (-1,-2,1,1),(1,2,-1,0),(-1,-1,1,-2),(1,-1,-2,0),
        (1,2,2,-2),(0,-2,-2,-2),(0,2,-2,0)]
assert all(abs(a[0])<=1 and max(map(abs,a))<=2 for a in rows)
U = 4*x-3
D = 4-3*x
Y = 3*D+U*(B*x+C*x**2)
num = Poly(sum(a*U**(i+j)*Y**(3-j)*D**(14-i)
               for i,row in enumerate(rows) for j,a in enumerate(row)),x)
assert num.nth(0)==num.nth(1)==num.nth(2)==0 and num.nth(3)!=0
print("Order 3 confirmed; B+C =",float(B+C))
