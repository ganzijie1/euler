# Comparing two harmonic jets with a normalized local logarithm

Take an odd prime p and put, in the prime field,
\[
 E(x)=\sum_{i=0}^{p-1} x^i/i!,\quad
 B(x)=\sum_{i=0}^{p-1} H_i x^i/i!,\quad
 C(x)=\sum_{i=1}^{p-1} x^i/i,\quad
 Q(a)=(a^{p-1}-1)/p\bmod p.
\]
Use the integer representatives \(1\le a<p\) in Q.
The quantity Q is the reduction of \(-\log_p(a)/p\), by
expanding the logarithm of \(a^{p-1}\) modulo \(p^2\).
Consider the set
\[
 S_z=\{1\le a<p:B(a)=(z+Q(a)-1/a)E(a)\}.
\]
We prove uniformly in z that \(|S_z|\ll p^{19/20}\).
The same proof allows a fixed nonzero scalar multiplying Q.
This extends the [one-point harmonic calculation](euler-mascheroni-exponential-period.md#keeping-the-harmonic-boundary-jet-in-the-incidence-problem)
to a function depending on integer lifts. The chosen normalization
requires separate justification in any comparison with the real period.

## A joint nonvanishing lemma

Fix \(0<h<p\), \(y=x+h\), and specialize the five variables
\((U,V,T,S,W)\) to \(E(x),B(x),E(y),B(y),C(-x/h)\).
Let \(R=\binom{L+5}5\), \(L<p\), and \((R+1)(A+2R)<p\).
No nonzero polynomial of x-degree below A and total degree
at most L in the five variables vanishes modulo \(x^p\)
under this specialization.

Use the derivation over \(K=\mathbb F_p(x)\) extending
\(\partial_x\) with
\[
 \delta U=U,\quad \delta V=V+(U-1)/x,\quad
 \delta T=T+h/y,\quad\delta S=S+(T-1)/y,\quad
 \delta W=-1/y.
\]
Then \(xy\delta\) specializes to \(xy\,d/dx\) modulo \(x^p\)
by \(xE'=xE+x^p,\ xB'=xB+E-1\) and
\(xy(d/dx)C(-x/h)=x^p-x\).
For an input polynomial P let M be the K-span of its iterates
under \(xy\delta\). The first r iterates, including P, form a
basis if the rank is r, by stability after the first dependence.
Their x-degrees are below \(A+2R\).

Put \(g(y)=-E(y)/y^p\), so \(g'=g-1/y\).
The operator \(D=\delta^p\) is a derivation killing K. We have
\[
 DU=U,\quad DV=V-U/x^p+b_0,\quad DT=T-hg(y),
 \quad DS=S-T/y^p+b_1,\quad DW=1/y^p
\]
for some \(b_0,b_1\in K\). Indeed \(T-hg(y)\) is an
eigenvector of \(\delta\) of eigenvalue one. Apply
\((\delta-1)^p\) to V and S. The respective linear terms
come from differentiating \(1/x,1/y\) exactly \(p-1\) times.

On the polynomial space the difference \(N=D-D^p\) equals
\[
 -x^{-p} U\partial_V-y^{-p}(T-hg(y))\partial_S+y^{-p}\partial_W .
\]
This follows by iterating D on the generators since both
operators are derivations. The space M is stable under N.
In fact M is stable separately under
\(U\partial_V,\ \partial_S,\ \partial_W-T\partial_S\).
Append the N-image of a basis row to the basis and clear
\(x^p y^{2p}\) in that row. Every maximal augmented minor gives
\[
 f y^{2p}+j x^p y^p+l x^p E(y)=0
\]
with f,j,l of degree below p, the three individual minors
up to nonzero scalar factors. Reduction modulo \(y^p\)
forces \(l=0\) since x and \(E(y)\) are units there. Then
reduction modulo \(x^p\) after division by \(y^p\) forces
\(f=0\), and \(j=0\). Full rank needs no minor argument.

Apply successively the highest nonvanishing powers of
\(\partial_S,\partial_W-T\partial_S,U\partial_V\) to P.
This gives a nonzero polynomial F in U,T in M with x-degree
below A. As \(DF=(U\partial_U+T\partial_T)F-hg(y)\partial_T F\),
the same minor argument with \(y^p,E(y)\) places \(\partial_T F\)
in M. Iterating gives a nonzero polynomial in U alone, and
projection by D gives \(U^i\in M\) for some \(0\le i\le L\).
Here the eigenvalues are distinct and all differentiations
of highest powers have nonzero factorials.

An invertible r-column minor of the basis now expresses its
determinant times \(U^i\) as a polynomial combination of the
rows. If P vanished after specialization modulo \(x^p\), all
rows would vanish there, contradicting the unit \(E(x)^i\)
and the nonzero determinant of degree below p.

## Pairs at a fixed distance

For \(1\le a<a+h<p\), binomial expansion gives
\[
 (a+h)Q(a+h)=aQ(a)+hQ(h)-h C(-a/h).
\]
Indeed \(h C(-a/h)\) reduces
\((h^p+a^p-(h+a)^p)/p\). This identity uses the integers
before reduction, so there is no carry across p.

Use an auxiliary polynomial in \(X,Z,U,V,T,S,W\) of respective
degrees below A and L in the first two variables and total
degree at most L in the other five. Write \(Y=X+h\).
The following derivation specializes to \(xy\,d/dx\) at
\(X=x,Z=x^p\) and the five jets above, now exactly:
\[
 \begin{aligned}
 \mathcal D X&=XY,&\mathcal D Z&=0,\\
 \mathcal D U&=Y(XU+Z),&\mathcal D V&=Y(XV+U-1),\\
 \mathcal D T&=X(YT+Z+h),&\mathcal D S&=X(YS+T-1),\\
 \mathcal D W&=Z-X .
 \end{aligned}
\]
For every \(0\le i<M_0\) set \(Z=X\) in \(\mathcal D^i P\)
and substitute
\[
 V=(z+u-1/X)U,\qquad
 S=\left(z+\frac{Xu+hQ(h)-hW-1}{Y}\right)T .
\]
Require the resulting expression multiplied by \(X^L Y^L\)
to vanish identically in \(X,U,T,W,u\). No division by the
exponential values occurs. Degrees in the last four variables
are each at most L. Total degree in X,Z before substitution
increases by at most two per step. Thus the number of linear
conditions is at most
\[
 M_0 (L+1)^4 (A+3L+2M_0+1).
\]
Choose \(L=\lfloor p^{1/10}/2\rfloor,\ A=L^5,\ 
M_0=\lfloor L^2/1000\rfloor\). For sufficiently large p
the count is less than \(ALR\) and the nonvanishing lemma
applies. A nonzero solution specializes to a nonzero polynomial:
divide away the lowest Z power and apply the lemma to the
constant Z coefficient modulo \(x^p\).

Its degree is at most \(A+2pL\). At each pair of hits a and
\(a+h\) it has multiplicity at least \(M_0\), since the
substitution works with \(u=Q(a)\), \(a(a+h)\ne0\), and
\(M_0<p\). Thus the number of such pairs is \(O(p^{9/10})\)
with an absolute constant. In the ordered hit list, at most
\(p/H\) consecutive gaps exceed H, while smaller gaps number
\(O(Hp^{9/10})\). Set \(H=\lfloor p^{1/20}\rfloor\) to
obtain the asserted bound. Small primes are absorbed in the
constant.

This does not show that a rational real connection constant
produces any such hits. Even the unscaled p-adic logarithm
vanishes modulo p on units. Passing to Q changes the comparison
by a factor of p and needs information at the next precision.

## Which integer lifts can match the boundary?

For a change of lift to \(a+p f(a)\), binomial expansion gives
\[
 Q(a+p f(a))=Q(a)-f(a)/a .
\]
Where \(E(a)\ne0\) there is exactly one choice of the next digit
that enforces the congruence. It is
\[
 f_z(a)=a(z+Q(a)-B(a)/E(a))-1 .
\]
Thus arbitrary choices can enforce agreement at almost every
point, since the earlier [exponential incidence bound](euler-mascheroni-exponential-period.md#finite-field-incidence-bound-for-the-exponential-curvature-line)
gives \(O(p^{2/3})\) zeros of E. The following restriction
applies to choices varying algebraically with a.

Suppose f is rational over the prime field with numerator and
denominator degrees at most d. Exclude its poles. The number
of agreements with \(f_z\) is
\[
 O\left(p^{19/20}+p^{11/12}(d+1)^{1/12}\right).
\]
Indeed use the same substitution with u the shifted quotient
at a, but replace \(hQ(h)-hW\) by
\(hQ(h)-hW+f(X)-f(Y)\) in S. Clearing the two new denominators
to power L adds at most \(2dL\) to the X-degree bound. Take
\[
 L=\left\lfloor\tfrac14\min\{p^{1/10},(p/(d+1))^{1/6}\}\right\rfloor,
 \quad A=\lfloor p/(4L^5)\rfloor,\qquad
 M_0=\lfloor L^2/1000\rfloor .
\]
If L is below an absolute constant the asserted bound is
trivial. Otherwise \(R+1\le L^5,\ L^{10}\le p/4^{10}\)
and \(dL^6\le p/4^6\). These give the nonvanishing inequality
and \(2dL<A/10\), so the dimension inequality still holds.
The fixed gap count is \(O(p/L)\) since the degree after
specialization is unchanged. Take \(H=\lfloor\sqrt L\rfloor\)
in the gap argument. In
particular any rational lift matching a fixed positive
proportion must have degree \(\gg p\), with the constant
depending on that proportion.

The [finite field checks](gamma_fermat_incidence.py) test
the five derivative identities, the joint specialization ranks
in small degrees and the integer lift addition formula.

## Frobenius expressions for lifts

The same bound holds for the incidence
\[
 B(a)=(z+f(a)+b(a)Q(a))E(a)
\]
with rational functions f,b of degree at most d. In the pair
substitution take u to be \(Q(a)\), then replace both right
sides by their expressions using u and
\((Xu+hQ(h)-hW)/Y\) for \(Q(a+h)\).
The denominator clearing and the resulting polynomial
coefficients cost \(O((d+1)L)\) in X-degree, by multiplication
by both pairs of denominators to power L and \(Y^L\). The
degree in each of the four remaining variables stays at most L.
The same parameter choice works, with a smaller absolute factor
in L if needed.

For instance let a lift be a quotient \(P(a,a^p)/D(a,a^p)\)
of integral polynomials of total degree at most d, defined
where the denominator is a unit. Assume \(P(X,X)-XD(X,X)\)
vanishes coefficientwise modulo p, and write it as \(pJ(X)\).
Modulo \(p^2\) the quotient equals
\[
 a+p\frac{J(a)+aQ(a)(P_2(a,a)-aD_2(a,a))}{D(a,a)}
\]
where the subscript denotes the second partial derivative
in the sense of differentiation once in the second argument.
Its Fermat quotient is therefore affine in \(Q(a)\) with
rational coefficients of degree \(O(d+1)\). Even a formula
using any finite list of \(a^{p^j}\) with \(j\ge1\) has the
same restriction at this precision, since all these arguments
are congruent to \(a^p\bmod p^2\). Consequently positive-density
agreement requires degree \(\gg p\) in the formal arguments
before Frobenius substitution.
