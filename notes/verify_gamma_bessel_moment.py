from sympy import Matrix, eye, symbols, cancel, expand, ilcm, Poly
from verify_gamma_bessel_five import step
x=symbols('x')
T=Matrix([[8*x*x-4*x+1,-4*(3*x*x-2*x+1)/x,-4/x,4/x],
          [-4*x**3,8*x*x+1,-4*x,0],
          [4*x**3,-4*x*x*(x+2),8*x*x+4*x+1,-4*x],
          [4*x**4*(x-2),16*x**3,-4*x*(3*x*x+2*x+1),8*x*x+1]])
for j in range(2,43):
    M=step(j-1)
    assert all(str(T[i,k].subs(x,j))==str(M[i,k]) for i in range(4) for k in range(4))
B=eye(4).col_join(T).col_join(T.subs(x,x+1)*T)
C=Matrix.vstack(B,B*x,B*x**2).applyfunc(lambda p:cancel(p*x*(x+1)).expand())
R=Matrix.hstack(*[C.applyfunc(lambda p:p.coeff(x,i)) for i in range(15)])
V=R.T.nullspace()
L=Matrix.hstack(*V).T*Matrix.vstack(eye(12),eye(12)*x,eye(12)*x**2)
L=Matrix.vstack(*[row*ilcm(*[v.q for f in row for v in Poly(f,x).all_coeffs()]) for row in [L.row(j) for j in range(L.rows)]])
assert (L*B).applyfunc(cancel).is_zero_matrix
rows=sorted(range(L.rows),key=lambda i:sum(abs(f.expand().coeff(x,2)) for f in L.row(i)))
L=L[rows,:]
L=L[list(L.subs(x,2).T.rref()[1]),:]
assert L.rows==8
print(L)
print([sum(abs(f.expand().coeff(x,2)) for f in L.row(i)) for i in range(8)])

