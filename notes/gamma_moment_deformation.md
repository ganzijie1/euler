# Rational thresholds with the same moment and leading local tests

We use the [inverse exponential integral](gamma_inverse_ein.md)
and write \(X=e^\gamma,\ G(z)=\sum_{n\ge1}a_n z^n\). The
following deformation tests the strength of the archimedean
and finite-place conditions together.

For every prescribed finite prefix there exists a neighborhood
of gamma in which **every** real c, including rational choices,
is realized by a rational coefficient series
\(\widetilde G=\sum_{n\ge1}\widetilde a_n z^n\) with that same
prefix and the following properties.

* Its coefficients have the positive moment representation
  \(\widetilde a_n=\int_0^{e^c} y^{n-1}\widetilde D(y)\,dy\)
  with strictly increasing continuous density from zero to one.
  Near both endpoints \(\widetilde D(y)=D(e^{\gamma-c}y)\).
* The exact binary valuations persist. For odd primes and
  \(l=\lfloor(n-1)/p\rfloor\) the denominator cost is at most
  \(2l+v_p(l!)\). For \(l>0\) and \(r=n-1-pl\le p-2\),
  \[
  p^{2l}l!\widetilde a_n\equiv(-n)^l\widetilde a_{r+1}
  \pmod p.
  \]
  Thus all prefix denominators and all local radii coincide
  with those of G.
* The coefficients of \(\widetilde G(ze^{-qz})\) obey the same
  rational candidate denominator formulas. At \(q=c\), the
  nth coefficient multiplied by n tends to one with deficit
  asymptotic to \(1/\log n\).

This construction leaves the nonlinear differential equation
for G whenever \(c\ne\gamma\). Uniqueness at derivative one
would otherwise force G itself.

## Rational meshes from the local constraints

Proceed by increasing n. For an odd prime with \(p\le n-1\),
write \(e_p=2l+v_p(l!)\). The right side of the congruence is
already known and integral at p since \(r+1<p\). This specifies
one residue class for \(p^{e_p}\widetilde a_n\) modulo p since
\(l!/p^{v_p(l!)}\) is a unit. When \(r=p-1\) impose only the
denominator bound. At 2 impose
\(2^{n-1-v_2(n)}\widetilde a_n\equiv1\pmod2\).

With \(D'_n=2^{n-1-v_2(n)}\prod_{2<p<n}p^{e_p}\), these
conditions allow a full arithmetic progression of numerators
over \(D'_n\), of step at most \(\prod_{p\le n}p\) by the
Chinese remainder theorem. The resulting mesh in the rationals
is bounded above by \(\exp(-2n\log n+O(n))\) by the prefix
denominator formula. The binary exponent differs from that
prefix exponent by only \(O(\log n)\).

## Positivity while prescribing the moments

Fix a closed interval \([a,b]\) strictly inside \((0,X)\).
It stays inside \((0,e^c)\) for c close to gamma. On it the
derivative of \(D(e^{\gamma-c}y)\) has a uniform positive
lower bound, by the strict boundary derivative formula.
For every \(n\ge1\) there is a continuously differentiable
function \(\phi_n\) supported on the interval with
\[
 \int y^{j-1}\phi_n(y)\,dy=\delta_{jn}\quad(1\le j\le n),
 \qquad \|\phi_n\|_{C^1}\le C^n .
\]
Indeed take the derivative of order \(n-1\) of
\(((y-a)(b-y))^{n+1}\) inside the interval and extend by zero.
Normalize by \((-1)^{n-1}(n-1)!\) times the integral of the
undifferentiated polynomial. Integration by parts proves the
moment identities. The extension is continuously differentiable
by the endpoint multiplicities. The normalizing integral is at
least a fixed exponential by restriction to the middle third.
After affine rescaling the two derivative bounds follow from
binomial expansion and \(\binom{2n+2}n\le4^{n+1}\), enlarging C.

Start with the rescaled density and correct the nth moment
by adding the required difference times \(\phi_n\). First
choose a cutoff N at least the prescribed prefix length, so
large that the sum beyond N of the mesh bounds times \(C^n\)
is less than one quarter of the derivative lower bound.
Through N retain the original rational moments exactly. These
finite corrections tend to zero in \(C^1\) as c tends to gamma,
by their triangular construction. Restrict c so that their
total norm is also less than a quarter of the derivative bound.
After N choose the nearest allowed moment on the current mesh
at each step. The corrections converge in \(C^1\) on the
interval and preserve strict increase. Earlier moments never
change. This proves the first two assertions, including the
exact odd prime costs at \(n=lp+1\).

## The critical composition

The support of the corrections can be chosen inside
\((0,1/4)\). Hence \(\widetilde G(z)-G(e^{c-\gamma}z)\)
is analytic for \(|z|<4\) by the moment representation.
After substitution \(z e^{-qz}\) this difference is analytic
on \(|z|\le4/3\) for the range of q in the original test.
The same cut argument for the rescaled G puts the threshold
at \(q=c\) and gives the stated asymptotic. The denominator
proof there used only the local bounds, their leading unit
cases and the binary valuations, all preserved here.

## Rigidity under agreement at all odd primes

Consider any two such coefficient lists, with both endpoints
strictly below 2, and suppose that their differences are
integral at every odd prime, in every degree. They coincide.
In fact the binary bound implies that
\(2^{n-1}(\widetilde a_n-a_n)\) is an integer. These integers
are the moments of an absolutely continuous signed measure
\(\sigma\) supported in \([0,L]\), for some \(L<4\), by
scaling the integration variable by two.

Here is an elementary proof of uniqueness. There exists a
nonconstant integer polynomial P with \(\|P\|_{[0,L]}<1\).
To see this take the monic shifted Chebyshev basis of degrees
0 through d. Its basis elements have sup norms \(M_0=1\),
\(M_j=2(L/4)^j\) for positive j. The change of basis has
determinant one. In these coordinates take the symmetric box
of half-widths \(1/(2(d+1)M_j)\). Its volume exceeds \(2^{d+1}\)
for large d since \(\prod M_j\) decays like \(\exp(-c d^2)\).
Minkowski's convex body theorem gives a nonzero integer
polynomial of sup norm at most \(1/2\).

Write \(h=\deg P\). For each \(0\le j<h\) the integers
\(\int t^jP(t)^k\,d\sigma\) tend to zero, hence vanish for
all \(k\ge K\) with one K for the finite list of j. The
polynomials \(t^jP^i\) for \(0\le j<h,\ i\ge0\) span all
polynomials by their distinct leading degrees. Thus all
moments of \(P^K\sigma\) vanish. Polynomial approximation
forces this measure to vanish, and absolute continuity
excludes support on the finite zero set of P. The two
densities therefore agree almost everywhere, in particular
their endpoints agree.

The same proof works if a fixed integer clears the odd
denominators of all differences, or if agreement begins
in a fixed degree, by scaling the measure or multiplying
by a fixed power of t before applying the argument.

## A quantitative tolerance for denominators

Write \(U<2\) for the larger endpoint of two such models,
and let \(B_N\) be the least common odd denominator of the
coefficient differences through degree \(N+1\). If the two
models differ then
\[
 \limsup_{N\to\infty}\frac{\log B_N}{N}
 \ \ge\ \tfrac12\log(2/U).
\]
Indeed for the scaled measure take \(L=2U\). For any fixed
\(\eta>\sqrt{L/4}\) below one, the same box with half-widths
\(\eta^d/((d+1)M_j)\) has volume larger than \(2^{d+1}\)
for all large d. It yields a nonzero integer polynomial of
degree \(h\le d\) with sup norm at most \(\eta^d\le\eta^h\).
If the limsup were below \(-\log\eta\), the integers
\[
 B_{kh+j}\int t^j P^k\,d\sigma,\qquad 0\le j<h,
\]
would tend to zero. Proceed as above, then let \(\eta\)
decrease. At endpoints near \(e^\gamma\) this permits an
odd denominator log rate near \((\log2-\gamma)/2\).

## Sharp strict threshold when only 3 is allowed

Suppose the odd denominators of the differences are powers of
three. The preceding lower bound improves to
\[
 \limsup_N \log B_N/N\ \ge\ \log(2/U).
\]
Indeed assume a smaller slope, pick \(\lambda\) strictly
between the limsup divided by \(\log 3\) and
\(\log(2/U)/\log3\). Multiply the scaled signed measure by
a fixed power of three to ensure that its moments of degree j
have denominators dividing \(3^{\lceil\lambda j\rceil}\)
for all j. In the box proof restrict monomial coefficient j
to multiples of \(3^{\lceil\lambda j\rceil}\). The new lattice
has covolume \(3^{\lambda d^2/2+O(d)}\). Since \(3^\lambda L<4\)
the box for sup norm \(1/2\) still gives a nonzero polynomial.
The coefficient restriction is closed under multiplication
by subadditivity of the ceiling. The integral argument now
uses \(3^{\lceil\lambda j\rceil}t^jP^k\) and proves equality.

Conversely for every \(\kappa>\log 2-\gamma\), arbitrarily
close to the original endpoint one can realize rational c
different from gamma with \(\limsup\log B_N/N<\kappa\)
and any given finite prefix. This version retains the exact
binary valuations, the prefix denominators, the real threshold
and all principal parts at primes above 3. It need not retain
the recursive congruences with the *changed* low coefficients
on their right sides.

Choose \(\lambda\) with
\(\log 2-\gamma<\lambda\log3<\kappa\) and \(\lambda<1/2\).
Choose the correction interval strictly inside \((0,X)\)
of length \(w>4/(2\cdot3^\lambda)\), still inside \((0,e^c)\)
for all sufficiently close c. In place of the previous meshes
use the translates of the following lattices in degree n,
for all sufficiently large n,
\[
 a_n+\frac{2^{v_2(n)+1}}{2^{n-1}3^{\lfloor\lambda n\rfloor}}\mathbb Z .
\]
The correction cannot change the binary valuation and is
integral above 3. Its ternary denominator exponent is strictly
below \(2\lfloor(n-1)/3\rfloor\) for large n. This preserves
the prefix costs, including the attaining terms at \(3l+1\).

For convergence use the sharper estimate
\(\|\phi_n\|_{C^1}\ll_w n^3(4/w)^n\). On the unit interval
the second derivative of the unnormalized shape
\[
 \frac1{(n-1)!}\left(\frac{d}{dx}\right)^{n-1}
 (x(1-x))^{n+1}
\]
equals, up to sign, \(n(n+1)\) times the shifted Legendre
polynomial of degree \(n+1\), by Rodrigues' formula. Its
absolute value is bounded by \(n(n+1)\). Integrating twice
from zero controls the first derivative and the shape itself.
The normalizing beta integral has size \(\asymp 4^{-n}/\sqrt n\),
and transfer to the interval costs \(w^{-n}\) for the shape
and \(w^{-n-1}\) for its derivative. The correction norms
are therefore summable by the strict inequality on w.
The triangular construction applies as before. The correction
series is analytic off the cut starting at \(1/b>e^{-c}\)
by its integral formula. This is enough for the contour
proof in a disk of radius just larger than one at \(q=c\).

## Propagation when both models satisfy the recursive congruences

If two different lists satisfy the local conditions in the
first section with their own coefficients on the right, then
the common odd denominator \(B_N\) of the differences satisfies
\[
 \log B_N=2N\log N+O(N).
\]
In fact let \(\delta_j\) denote the differences, and choose
any fixed m with \(\delta_m\ne0\). For every sufficiently large
prime p and **every** positive integer l one has
\[
 p^{2l}l!\delta_{lp+m}\equiv(-m)^l\delta_m\not\equiv0\pmod p.
\]
Here \(m<p\), and the finitely many prime divisors of the
numerator and denominator of \(\delta_m\) are excluded.
Taking \(l=\lfloor(N+1-m)/p\rfloor\) gives the same lower
bound as the odd part of the exact prefix denominator through
degree \(N+2-m\), up to finitely many primes. Those primes
cost \(O_m(N)\) in log weight and the original denominator
bound supplies the upper estimate. In particular agreement
at a single sufficiently large prime to all required depths
would exclude a particular fixed nonzero difference coprime
to that prime. Agreement at infinitely many primes already
at the first block \(p+m\), for every fixed m, implies equality.

Thus the one-prime deformation cannot in general keep the
recursive comparisons. In contrast the first construction
does keep them and necessarily pays the full factorial-scale
cost in the coefficient differences whenever c differs from gamma.
