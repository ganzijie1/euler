# Exponential integral and the mean order comparison

**Status.** The irrationality of Euler's constant remains
unproved in this investigation. The [two boundary calculations](#comparing-identical-rational-lifts-at-the-two-places)
reduce the missing transfer to a precise question. Under a
hypothetical equality \(\gamma=q\in\mathbb Q\), does the real
normalization imply \((p-1)q\equiv U_1(0)\pmod p\) at infinitely
many good odd primes? The right side vanishes modulo p. This
transfer would contradict \(q\ne0\). The local equations alone
do not establish it.

The [integer sign test](#a-sign-certificate-using-only-integers)
is an alternative exact reduction. The [compact moments](#restoring-positivity-and-the-denominator-cost)
give explicit approximations with a denominator obstruction.
The [two-lift calculation](#two-compatible-lifts-without-simultaneous-small-jets)
explains why simultaneous small Taylor coefficients cannot be
deduced just from real decay.

The [OpenAI preprint, introduction](https://github.com/openai/math/blob/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex)
uses a linear upper bound on mean truncated orders in a specific
comparison of germs. Here we test two different filtrations for
the exponential integral. No estimate from the preprint is assumed
to hold for this irregular differential equation.

For \(x>0\) put
\[
 F(x)=\int_0^x (1-e^{-t})\,dt/t,\quad
 V_r(x)=F(x)-\log x-r=\gamma-r+E_1(x),\quad
 E_1(x)=\int_x^\infty e^{-t}\,dt/t .
\]
The constant follows by subtracting \(\log n\) from
\(H_n=\int_0^n(1-(1-t/n)^n)\,dt/t\), splitting at one and
using dominated convergence (the respective bounds are 1 and
\(e^{-t}/t\)). Differentiation then gives the identity for all x.

## Ordinary jets

At any positive point the restrictions of polynomials in
\((e^{-x},V_r)\) of total degree at most D have dimension
\(M=(D+1)(D+2)/2\). Indeed continuation around zero translates
the second coordinate by \(-2\pi i\) while fixing the first.
A vanishing polynomial would have infinitely many roots in the
second variable for every x near the point, so all coefficients
would vanish. Each jet order imposes at most one new linear
condition. Thus the mean order truncated at L in a basis adapted
to vanishing is at least
\[
 M^{-1}\sum_{j=0}^{M-1}\min(j,L)
 =L-L(L+1)/(2M)\qquad (0\le L\le M).
\]
Taking \(L=\lfloor CD\rfloor\) rules out an upper bound \(KD\)
uniform in C for this particular one-variable restriction,
regardless of r. Rationality of the connection constant gives
no extra jet direction here.

## Exponential decay at infinity

For a nonzero polynomial P define
\(\nu(P)=\lim_{x\to\infty}-x^{-1}\log|P(e^{-x},V_r(x))|\).
Put \(a=\gamma-r\) and expand \(P(X,a+Y)\). If m is its least
total degree and j is the least Y exponent at that degree with
nonzero coefficient b, then
\[
 P(e^{-x},V_r(x))\sim b e^{-mx}x^{-j}.
\]
Indeed \(E_1(x)=e^{-x}x^{-1}(1+O(1/x))\) by integration by parts.
Thus \(\nu\) is precisely order at the point \((0,a)\).
Over the complex numbers its mean in an adapted basis is
\(\sum_{m=0}^D m(m+1)/M=2D/3\), independent of a.

Over the rationals the subspace with \(\nu\ge l\) for \(1\le l\le D\)
is exactly the set of \(\sum_i X^i P_i(Y)\) such that
\(P_i\) has a zero of multiplicity at least \(l-i\) at a for
every \(i<l\). If a is transcendental this forces divisibility
by \(X^l\), with mean \(D/3\). If a is algebraic of degree f,
the required factor is the minimal polynomial to power \(l-i\)
by separability. A rational adapted basis is given by
\(X^i m_a(Y)^jY^s\) for \(0\le s<f,\ i+fj+s\le D\),
with orders \(i+j\) in the filtration (for \(a=0\), \(s=0\)).
Indeed their leading degrees give triangularity and the
divisibility conditions select exactly the terms with
\(i+j\ge l\). Equivalently the mean is
\[
 D/3+M^{-1}\sum_{u=0}^D(D-u+1)\lfloor u/f\rfloor.
\]
For rational r, a strict deficit from \(2D/3\) at any positive
D over the rationals would therefore prove irrationality of
gamma. A linear bound alone allows the rational case. The
missing step is an arithmetic estimate giving a strict deficit
without presupposing the degree of the connection constant.

## Integral structure of the factorial coefficients

The [rank-two calculation](euler-mascheroni-exponential-period.md#marked-versus-unmarked-stokes-data-for-the-rank-two-system)
gives the asymptotic coefficients of \(xe^x E_1(x)\) in \(1/x\)
as \((-1)^j j!\). The formal series has real radius zero
and p-adic radius \(p^{1/(p-1)}\) by Legendre's formula.
On its p-adic boundary the terms fail to tend to zero, since
their norms are \(p^{s_p(j)/(p-1)}\), where \(s_p\) is digit sum.

The n by n Hankel matrix of these coefficients has Smith factors
\((j!)^2\) for \(0\le j<n\). Indeed remove signs by row and column
sign changes and write \(H_{ij}=(i+j)!\). With
\(B_{ij}=\binom ij i!/j!\) for \(j\le i\) and zero otherwise,
\[
 H=B\operatorname{diag}((j!)^2)B^t.
\]
Vandermonde convolution proves the identity entry by entry.
As B is integral unitriangular the factors already form a
divisibility chain. At any fixed prime the log of the index
of the row span in its saturation is therefore
\[
 2\log p\sum_{j<n}v_p(j!)
 =\frac{\log p}{p-1}n^2+O_p(n\log n).
\]
In particular rank modulo p is exactly \(\min(n,p)\).
The index is independent of the proposed r because all these
coefficients belong to the decaying part. For the full function
\(xe^x V_r\), the extra term \((\gamma-r)xe^x\) precludes
the same expansion on the positive ray unless \(r=\gamma\).
Replacing the full function by its factorial coefficients thus
removes the very parameter that the arithmetic comparison needs.

## Adding the logarithmic moments

For coprime integers a,b with \(b>0\) set \(r=a/b\) and
\(L_{ij}=(i+j)!H_{i+j}\), with \(H_0=0\) here denoting the
zeroth harmonic number. The block form
\[
 C(a,b)=\begin{pmatrix}0&bH\\bH&bL-aH\end{pmatrix}
\]
contains the actual signed moments, since
\((L-rH)_{ij}=\int_0^\infty t^{i+j}(\log t+\gamma-r)e^{-t}dt\).
Its integral congruence decomposition is the direct sum over
\(0\le j<n\) of
\[
 (j!)^2\begin{pmatrix}0&b\\b&bH_j-a\end{pmatrix}.
\]

Indeed take the functional with moments
\(M_i(z)=\prod_{h=1}^i(h+z)\), so that \(M(0)=H\) and
\(M'(0)=L\) in Hankel notation. The coefficient matrix U(z) of
the monic orthogonal polynomials (rows in increasing degree) has
entries
\[
 U_{ji}(z)=(-1)^{j-i}\binom ji\prod_{h=i+1}^j(h+z).
\]
For real \(z>-1\) the measure is \(t^ze^{-t}dt/\Gamma(1+z)\).
The row polynomial equals
\((-1)^je^t t^{-z}(d/dt)^j(e^{-t}t^{j+z})\).
Integrating by parts j times gives
\(U(z)M(z)U(z)^t=\operatorname{diag}(j!M_j(z))\).
Differentiate at zero. With \(U=U(0),V=U'(0)\), the integral
unitriangular block matrix with rows \((U,0),(V,U)\) gives
the claimed congruence after interleaving the coordinates.

For \(d_j=(j!)^2\), the Smith factors of each block are
\[
 g_j=\gcd(bd_j,d_j(bH_j-a)),\qquad (bd_j)^2/g_j .
\]
The whole Smith form follows by sorting prime valuations
independently. At \(p\nmid b\), \(v_p(g_j)=v_p(d_j)+
\min(0,v_p(H_j))\). At \(p\mid b\) a cancellation can occur
when \(v_p(H_j)=-v_p(b)\), so the numerator must be retained.
For example \(j=3,b=3\) gives \(bH_j=11/2\), congruent to
1 modulo 3. Taking \(a=1\) or 2 changes the valuation of
\(g_3\) by one, while the earlier blocks are unchanged.
Every block has negative determinant, so the full real inertia
is always \((n,n)\). The lower coordinate subspace carrying
the signed moments must be tracked separately under congruence.

### Sparsity of the numerator dependence

Fix \(p\mid b\), write \(h=v_p(b)\), and use
\(v_p(H_0)=+\infty\). For odd p the number of j below n with
\(v_p(H_j)=-h\) is
\[
 O_{p,h}(n^{\theta_p}),\qquad
 \theta_p=\log_p((p+1)/2)<1.
\]
Indeed \(H_{pm+d}=H_m/p+U_{m,d}\) for \(0\le d<p\),
where U is p-integral. A parent of valuation less than one
has children of valuation exactly one less than its own.
Consequently any j of valuation \(-h\) has an ancestor
\(\lfloor j/p^{h+1}\rfloor\) of valuation at least one.
For a parent of valuation at least one, the children of valuation
at least one solve \(H_m/p+H_d=0\bmod p\). Consecutive d
cannot both solve it since \(1/(d+1)\) is a unit. At most
\((p+1)/2\) children survive. Starting from zero, allowing
leading zero digits and bounding the final \(h+1\) digits
trivially proves the estimate. For p equal to two,
\(v_2(H_j)=-\lfloor\log_2 j\rfloor\) for positive j by the
unique largest power of two among the denominators. Thus only
the fixed interval \([2^h,2^{h+1})\) can contribute.

For two coprime-to-b numerators a and a', the sum of absolute
differences of the ordered p-adic Smith exponents is at most
twice h times this exceptional count. Indeed each exceptional
block changes its first exponent by at most h and its second by
the opposite amount. Sorting can only decrease the total distance
by the two-term rearrangement inequality. Hence even aggregate
Smith data normalized by n have vanishing sensitivity to the
numerator for every fixed denominator.

For a check at \(n=4,b=3\) both lists start with
\(1,1,1,9,18,18\). The last pair is \(216,216\) for \(a=1\)
and \(72,648\) for \(a=2\).

## Keeping the lower subspace gives a one-sided counting test

Write \(A_n\) for the matrix with diagonal \(H_i\) and
off-diagonal entries \(-1/|i-j|\) in indices \(0\le i,j<n\).
This is L in the ordinary orthonormal Laguerre basis. Indeed
the generating function of the matrix of log moments is
\[
 \frac{\log(1-u)+\log(1-v)-\log(1-uv)-\gamma}{1-uv},
\]
by integration of the two Laguerre generating functions against
\(e^{-t}\log t\), and adding gamma times the identity gives A.
Let J be the ordinary Laguerre Jacobi matrix with diagonal
\(2i+1\) and edges \(-i\) between \(i-1,i\).
Write \(I_n(r)\) for the negative index of \(A_n-rI\),
\(K_n\) for the negative index of \(J_n-I\). Then
\[
 r=\gamma\quad\Longleftrightarrow\quad
 I_n(r)-K_n\in\{0,1\}\text{ for all }n.
\]
Moreover a negative difference certifies \(r<\gamma\), and a
difference at least two certifies \(r>\gamma\).

Put \(z=\exp(r-\gamma)\). The form on polynomials of degree
below n has weight \((t-z)w(t)\) with
\(w=e^{-t}(\log t-\log z)/(t-z)\). Thus \(I_n(r)\) counts
the zeros below z of the degree n orthogonal polynomial for w.
The [node comparison](euler-mascheroni-exponential-period.md#counting-negative-directions-by-ordinary-laguerre-zeros)
applies directly at degree n. Indeed \(w/e^{-t}\) decreases
and \(tw/e^{-t}\) increases, by the integral of
\(1/(st+(1-s)z)\) over \(0\le s\le1\). Hence w nodes lie
below the ordinary nodes, which lie below tw nodes by min-max.
The tw nodes strictly interlace the w nodes by the Christoffel
formula at zero. Consequently \(I_n(r)\) exceeds the ordinary
count below z by either zero or one. This proves both sign
certificates including at a node. The ordinary Laguerre zero count
on the fixed interval between z and one gives
\[
 I_n(r)-K_n=\frac{2\sqrt n}{\pi}(e^{(r-\gamma)/2}-1)+O_r(1).
\]
Thus even eventual membership in the two-element set suffices.
The unresolved assertion is escape for each rational r.

### Sharper upper count

Let \(K_{n-1}^{(1)}\) count the zeros below one for the associated
Laguerre polynomial with weight \(te^{-t}\) and degree \(n-1\).
If \(r\le\gamma\), then
\[
 I_n(r)\le 1+K_{n-1}^{(1)}.
\]
Restrict to polynomials divisible by t, losing at most one
negative direction. The new positive weight \(t^2w\) has
increasing ratio to \(te^{-t}\), so its nodes are at least as
large as the associated Laguerre nodes. The cut is \(z\le1\).
The associated polynomial is the negative derivative of the
ordinary polynomial, hence the new bound is either \(K_n\) or
\(K_n+1\) by interlacing. In particular at orders where the
bound equals \(K_n\), a necessary condition for equality is
\[
 (-1)^{K_n}\det(A_n-rI)\ge0 .
\]
The script gamma_jet_inertia.py counts nodes by sign variations
in the three-term recurrence and uses the characteristic
polynomial of an integer matrix for the middle index. It finds
\(I_8(0)=1<K_8=2\) and
\(I_{11}(1)=3>1+K_{10}^{(1)}=2\).

### A sparse determinant sign criterion with a density gap

For \(0\le r\le1\), let
\[
 n_m=\left\lfloor\pi^2m^2/4\right\rfloor,\qquad
 D_m(r)=(-1)^m\det(A_{n_m}-rI).
\]
If \(r=\gamma\) then \(D_m(r)>0\) eventually. For every other
r in this interval the m with \(D_m(r)<0\) have lower density
at least \(1/10\).

To prove this, allow a general cut \(z=e^{r-\gamma}\) in the
two node comparisons. If \(L_n(z)\) and \(L_{n-1}^{(1)}(z)\)
are nonzero with opposite signs then the ordinary count below z
exceeds the associated count by exactly one, by interlacing and
positivity at zero. The lower bound for the strict negative
index and the upper bound for the nonpositive index coincide
(use the same restriction proof with a weak inequality).
Thus the determinant is nonzero with the sign of \(L_n(z)\).

Write \(\alpha=\sqrt z\). By the [fixed-argument asymptotic
for Laguerre polynomials](https://dlmf.nist.gov/18.15#iv)
(18.15.14–16), after division by positive factors the two
polynomials at \(n=n_m\) are
\[
 \cos(\pi m\alpha-\pi/4)+O_r(1/m),\qquad
 \cos(\pi m\alpha-3\pi/4)+O_r(1/m).
\]
If \(m\alpha\) is within \(1/5\) of an integer j, their signs
for large m are \((-1)^j,(-1)^{j+1}\). This handles \(\alpha=1\).
Otherwise \(0<d=|\alpha-1|<1/3\), using
\(1/2<\gamma<2/3\) from \(H_6-\log 7<\gamma<H_6-\log 6\).
Each positive odd integer h gives an interval
\([(h-1/5)/d,(h+1/5)/d]\) of length \(2/(5d)>1\).
It contains at least \(1/(5d)\) integers m, since
\(\lfloor x\rfloor\ge x/2\) for \(x\ge1\). The intervals
are disjoint and \(dM/2+O(1)\) of them fit in \([1,M]\).
Here \(j=m\pm h\) has opposite parity to m, proving the bound.

For rational r the determinant sign is exact integer arithmetic
after clearing denominators. A proof that every rational r in
the interval gives infinitely many negative signs independently
of the value of gamma would suffice. The asymptotic above uses
the assumption \(r\ne\gamma\) in that direction.

### A sign certificate using only integers

Test every n with \(K_n=1+K_{n-1}^{(1)}\) for
\((-1)^{K_n}\det(A_n-rI)<0\). For rational r this takes only
integer operations. At gamma no n passes. For each other real
r in the unit interval the passing n have lower density at
least \(1/200\) among **all** positive integers.

Indeed use the successful m from the disjoint intervals above.
For each such m take all n with \(|2\sqrt n/\pi-m|\le1/40\).
At the cut one the phase divided by pi lies within \(1/40\)
of m before the Laguerre phase shifts. At z it lies within
\(1/5+(4/3)/40<1/4\) of the opposite-parity integer j.
For all sufficiently large m the two comparisons force the
certificate throughout this window. The windows are disjoint
and contain \(\pi^2m/40+O(1)\) indices each. The successful
m have count at least \(M/10+O_d(1)\) through M. In fact their
weighted sum is at least \(M^2/20-O_d(M)\) since each entire
interval at odd h contributes at least
\((h-1/5)/(5d^2)\), and the first q odd integers sum to
\(q^2\). Dividing by \(\pi^2(M+1)^2/4\) proves the claim.

In gamma_jet_inertia.py the first successful orders for
\(0,1,1/3,3/4\) are respectively \(8,11,19,43\).

### Exact treatment of zero determinants

At every tested order \(K_n=1+K_{n-1}^{(1)}\), the determinant
at gamma is strictly nonzero. In fact \(n=1\) fails the count
condition, and for \(n\ge2\)
\[
 n!L_n(1)\equiv(-1)^n,\qquad
 (n-1)!L_{n-1}^{(1)}(1)\equiv(-1)^{n-1}\pmod n.
\]
For the first formula every lower term contains the factor n
from the factorial quotient. For the second, the term k places
below the leading one has absolute value
\(\binom nk k!\binom{n-1}k\), a multiple of n when \(k\ge1\).
Thus at the cut one neither endpoint is a zero. The upper
bound applies to the nonpositive index and the lower to the
strictly negative index. When they agree there is no kernel.
Consequently a zero determinant at any tested order is also a
certificate of inequality.

### The first prime residues can agree for opposite signs

Consider \(r=0,1/2\), with \(\alpha_r=e^{(r-\gamma)/2}\).
The elementary bounds \(H_{30}-\log31<\gamma<H_{30}-\log30\)
give \(0.56<\gamma<0.60\). Thus \(4\alpha_0\) is within
0.05 of 3 and \(4\alpha_{1/2}\) within 0.20 of 4.
There is a set of nonnegative integers q of bounded gaps for
which both \(q\alpha_r\) are within 0.01 of even integers.
Indeed the closure of the integer orbit in the torus of period
two is compact. Translates of this open neighborhood by the
orbit cover the closure, so a finite subcover gives a uniform
bound on the distance to a return time.

Take n with \(|2\sqrt n/\pi-(4+q)|<0.01\), using **even**
q by applying the same argument to the doubled orbit. These
windows give a set of positive lower density, as their lengths
grow linearly with q and the gaps between successive q are
bounded. For large n in them the phase comparisons apply at
all three cuts, with distance to the closest integer below
0.23. Thus the count bounds agree at one, \(K_n\) is even,
and the determinants for 0 and \(1/2\) are negative and
positive respectively.

At every odd prime \(n/7<p\le n/2\) for sufficiently large n,
the matrices \(p(A_n-rI)\) for both choices have identical
reduction. Grouping by residue modulo p gives blocks \(A_s\)
for \(2\le s\le7\), all nonsingular for large p by the
[finite block determinants](euler-mascheroni-exponential-period.md#uniform-exclusion-of-low-degree-eigenvalues)
in the preceding local calculation there. Thus even knowing
the exact valuation and first unit digit of each determinant
throughout that band does not determine the real sign.

## A differential recurrence for the signs

Write \(P_n(x)=\det(A_n-xI)\), \(P_0=1\), \(P_1=-x\).
The polynomials satisfy
\[
 n^2 P_{n+1}P_{n-1}=
 n^2P_n^2+P_nP_n''-(P_n')^2-P_nP_n'.
\]
Indeed let \(\tau_n(s)\) be the Hankel determinant of the
moments of \(e^{-st}(\log t+\gamma-x)\) for \(s>0\).
Changing variables gives
\(\tau_n(s)=s^{-n^2}P_n(x+\log s)\prod_{j<n}(j!)^2\).
Differentiating in s shifts a moment index by one with
a minus sign. In the first derivative only the last row
contributes, since other shifts duplicate rows. Differentiating
that minor by columns shifts only the last column. The
Desnanot–Jacobi identity on the final two rows and columns
of the order \(n+1\) moment matrix gives
\(\tau_{n+1}\tau_{n-1}=\tau_n\tau_n''-(\tau_n')^2\).
Substitution at one gives the claimed recurrence.

In particular when \(P_n(x)\ne0\), put
\(u_j=(\lambda_j(A_n)-x)^{-1}\). Then
\[
 n^2\frac{P_{n+1}P_{n-1}}{P_n^2}
 = n^2+n/4-\sum_j(u_j-1/2)^2.
\]
Opposite neighboring signs therefore require a nearby eigenvalue.
For a rational candidate the sum on the right can be evaluated
using only traces of the inverse and its square.

### Width of a sign transition

Uniformly for x in a fixed compact real interval, if
\(P_{n+1}(x)P_{n-1}(x)\le0\), then
\[
 \operatorname{dist}(x,\operatorname{spec} A_n)
 \le n^{-1}+O(n^{-2}).
\]
Conversely distances below \(n^{-1}-2n^{-2}\) force a strictly
negative product for all large n.

To see the needed spacing, let \(b_j\) be the ordered ordinary
zeros and \(c_j\) the ordered derivative zeros of \(L_n\).
Varying the cut in both count inequalities gives
\[
 c_{j-1}\le e^{\lambda_j(A_n)-\gamma}\le b_j,\qquad c_0=0 .
\]
For two successive eigenvalues in a fixed compact interval,
\(b_j,c_j\) lie between the corresponding exponentiated values.
By the same uniform asymptotic the phases \(2\sqrt{nb_j}\)
and \(2\sqrt{nc_j}\) are separated modulo pi by
\(\pi/2+O(n^{-1/2})\), since the two cosine phases differ by
pi over two up to \(O(n^{-1/2})\). Thus the local eigenvalue
spacing is at least a positive constant times \(n^{-1/2}\).

For nonsingular \(A_n-xI\), omit one closest eigenvalue from
the sum of squares in the recurrence. Within distance one the
remaining sum is \(O(n\sum_{k\ge1} k^{-2})\) by spacing, and
farther terms contribute \(O(n)\). Hence a nonpositive product
implies that the closest term satisfies \(|u_j-1/2|\ge n-O(1)\).
Conversely if the nonzero distance is below \(n^{-1}-2n^{-2}\)
that term alone exceeds the threshold after squaring. At distance
zero the polynomial recurrence gives \(-(P_n')^2\) on the right,
strictly negative by the disjoint zero brackets above.

### Motion under increasing the order

For the eigenvalues in increasing order, uniformly when
\(\lambda_{j,n}\) ranges over a compact real interval,
\[
 \lambda_{j,n}-\lambda_{j,n+1}=1/n+O(n^{-2}).
\]
Indeed at \(x=\lambda_{j,n}\) the neighboring product is
negative. At \(x=\lambda_{j,n}\pm 2/n\) it is positive by
the spacing and transition bounds. Hence there is a root on
each side within \(2/n\). On the left, interlacing leaves only
indices j at order \(n+1\) and \(j-1\) at order \(n-1\)
within this window. The latter is excluded since
\[
 e^{\lambda_{j-1,n-1}-\gamma}\le b_{j-1}(n-1)
 <c_{j-1}(n)\le e^{\lambda_{j,n}-\gamma}.
\]
Here \(c_{j-1}(n)\) comes from increasing the Laguerre weight
parameter from zero to one at degree \(n-1\). The strict middle
inequality follows by min-max, as multiplication of the weight
by t increases the Rayleigh quotient strictly on each polynomial.
If both eigenvalues were within the window, the intervening
nodes would be in a compact subset of the positive axis. Their
phases differ by half pi modulo pi up to \(O(n^{-1/2})\),
which excludes separation \(O(1/n)\). For \(j=1\) the extra
index is absent. Thus the left root belongs to \(P_{n+1}\)
at index j, and the two bounds on the transition give the claim.

Consequently on a range \(n\le m\le Cn\), for fixed \(C>1\),
\[
 \lambda_{j,m}=\lambda_{j,n}-\log(m/n)+O_C(1/n).
\]
One can use the first estimate on the starting compact interval
enlarged by \(\log C+1\) in both directions. Summation up to
the first possible exit precludes that exit.

### Comparing integer crossing times

Let \(T_j(r)=\min\{n:I_n(r)\ge j\}\). For any two fixed real
cuts r and s one has
\[
 T_j(s)=e^{r-s}T_j(r)+O_{r,s}(1).
\]
The first-order count gives \(T_j(r)=(\pi^2/4)e^{\gamma-r}j^2
+O_r(j)\) by inversion. At \(n=T_j(r)\), interlacing gives
\(\lambda_{j,n}<r\le\lambda_{j,n-1}\). These two eigenvalues
are in a fixed compact interval for large j. Indeed the counts
at \(r\pm1\) differ from j by terms of order \(\sqrt n\)
of opposite signs at both orders. The motion estimate gives
\(\lambda_{j,n}=r+O_r(1/n)\). Apply the summed estimate between
the two crossing times, whose ratio is bounded above and below,
to get \(\log(T_j(s)/T_j(r))=r-s+O_{r,s}(j^{-2})\).
This proves the bounded error. Both sequences use exact integer
matrix tests when the cuts are rational. Taking the ratio removes
the common leading factor containing gamma, so its control alone
leaves the absolute position of the crossings undetermined.

## Positivity after factorial normalization

The [positive moment test](euler-mascheroni-exponential-period.md#a-rational-hankel-pencil-detecting-the-actual-shift)
uses \(s_n(r)=n![1+n(H_n-r)]\). At \(r=\gamma\) this is a
positive moment sequence. For every real r and every fixed
\(\alpha>0\), however, the sequence
\[
 \frac{s_n(r)}{\Gamma(n+\alpha)}
\]
cannot be the moments of a positive measure on the nonnegative
axis, even after dropping any fixed number of initial terms.

Indeed suppose moments \(s_{n+k}(r)/\Gamma(n+k+\alpha)\)
were represented by a positive measure \(\mu\) for \(n\ge0\).
Their nth roots tend to one, forcing support in \([0,1]\).
Multiply its variable by an independent variable with density
\(u^{k+\alpha-1}e^{-u}\) (unnormalized). The resulting measure
has moments \(s_{n+k}(r)\), as does the signed measure
\[
 t^k(t-1)(\log t+\gamma-r)e^{-t}\,dt .
\]
Both measures have finite absolute exponential moments of
each rate below one, so equality follows by the analytic
Laplace transform and uniqueness. But on any small neighborhood
of one the product measure has density bounded below by a
positive constant. Indeed some \([\delta,1]\) has positive
mass under \(\mu\) and one can restrict the mixing variable
to this interval. The displayed continuous density vanishes at
one. Integrating over sufficiently short intervals gives a
contradiction.

For integer \(s\ge2\) the signed density on \((0,1)\) for the
normalization \((n+s)!\) is explicit. Put
\[
 w_s(x)=\frac{(1-x)^{s-1}}{(s-1)!},\qquad
 h_s(x)=\log\frac{x}{1-x}+H_{s-1}-r.
\]
Beta differentiation gives
\(\int_0^1 x^n w_s h_s\,dx=n!(H_n-r)/(n+s)!\).
Integration by parts yields the density
\[
 w_s-(xw_s h_s)'=
 \frac{w_s(x)}{1-x}\big[(sx-1)h_s(x)-x\big].
\]
At \(x=1/s\) its value is \(-w_s(1/s)/(s-1)\) for every r.
Thus even the candidate making the original Hankel pencil
positive cannot retain positivity under this operation.

## Restoring positivity and the denominator cost

For integers \(s\ge2\) put \(c_s=1/(2(s-1)^2)\) and
\[
 W_{s,r}(x)=(1-x)^{s-2}\big[(sx-1)h_s(x)+c_s\big].
\]
At \(r=\gamma\) the bracket is at least \(c_s/2\).
Indeed \(0<h_s(1/s)<1/(s-1)\) by the elementary harmonic
remainder estimate. Only \(x<1/s\) can give a negative product.
There \(h_s'(x)=1/(x(1-x))\ge s\), so with \(u=1-sx\)
the product is bounded below by \(u^2-u/(s-1)\).
For any other fixed r, take \(x=y/s\) with y strictly between
1 and \(e^{r-\gamma}\). The bracket tends to
\((y-1)(\log y+\gamma-r)<0\). Thus positivity at all s detects
the absolute constant.

Beta differentiation gives the moments
\[
 M_j=\int_0^1 x^j W_{s,r}(x)\,dx=
 \frac{(s-1)!}{(j+1)\cdots(j+s)}
 \left[1+j(H_j-r)+\frac{j+1+(j+s)c_s}{s-1}\right].
\]
For fixed s and fixed rational \(r\in[1/2,2/3]\), the least
common denominator \(D_N\) of \(M_0,\ldots,M_N\) satisfies
\[
 \log D_N=(3/2+o(1))N.
\]
Indeed take \(p>\sqrt{N+s}\) for large N. The consecutive
factors cost at most one p, and the harmonic term at most
one more. Both can occur only if \(2p\le N+s\).
At \(j=p-s\), \(H_{p-s}\equiv H_{s-1}\pmod p\) by pairing
the residues of \(H_{p-1}\). The bracket reduces to
\(s(r-H_{s-1})\), a unit for all sufficiently large p.
At \(j=2p-s\) the bracket times p reduces to \(-s\), also a
unit. These two choices attain the upper bounds whenever their
indices are in range. Smaller primes contribute \(O_s(\sqrt N
\log N)\) to the logarithm up to a fixed denominator depending
on r, since each factor costs \(O(\log N)\) in log weight per
prime. The prime number theorem gives the claim.

Suppose \(r=\gamma\) is rational. For every nonzero integer
polynomial P of degree at most N nonnegative on \([0,1]\),
the polynomial \(Q=(1-x)^{s-2}P\) is nonnegative and has
integer leading coefficient of absolute value at least one.
If \(d=\deg Q\), integration against the shifted Legendre
polynomial of degree d gives
\[
 \int_0^1 Q\,dx\ge\frac1{(2d+1)\binom{2d}d}.
\]
This follows from orthogonality, squared norm \(1/(2d+1)\),
leading coefficient \(\binom{2d}d\) and supremum one. Hence
\[
 D_N\int_0^1 P W_{s,\gamma}\,dx
 \ge\exp\big((3/2-\log4-o(1))N\big).
\]
The exponent is strictly positive. Clearing the entire moment
list at fixed s cannot yield a small positive integer.
Cancellation specific to P could still lower the cost.

### Parameters growing linearly

Suppose \(s/N\to v\) with finite \(v\ge0\). Put \(q=\lfloor v\rfloor\).
For fixed rational r in the same interval the precise rate is
\[
 \log D_N/N\to G(v)+E(v),\qquad G(v)=3/2+H_q+(v-q)/(q+1),
\]
\[
 E(v)=\sum_{k\ge1}
 \left[\min(1,(1+v)/(k+1))-\max(1/2,v/k)\right]_+ .
\]
Write
\[
 M_j=\frac{F_j}{s\binom{j+s}s},\qquad
 F_j=jH_j+Bj+C,\quad B=-r+(1+c_s)/(s-1),\quad
 C=s(1+c_s)/(s-1).
\]
Primes through \(\sqrt{N+s}\) cost \(O(\sqrt{N+s}\log(N+s))\)
in log weight by the factorial valuation formula. Discard also
prime divisors of the denominators of r, of \(2s(s-1)\) and
of the numerator of \(1+r+c_s\), costing \(O_r(\log(N+s))\)
in log weight above this threshold.

For each remaining prime through N, \(j=p-1\) gives a carry
in adding s to j and \(F_j\equiv1+r+c_s\pmod p\).
For \(p\le N/2\), \(j=2p-1\) gives a carry and
\(pF_j\equiv-1\pmod p\). For \(N/2<p\le N\) a double pole
is also possible if \(p\le j\le N\) and a carry occurs.
This last case requires including the extra bands below.

Write \(k=\lfloor s/p\rfloor+1\). The earliest possible
double pole for \(p>N/2\) occurs at \(j=p+kp-s\).
There \(pF_j\equiv-s\bmod p\). Thus the extra p occurs
precisely when \(kp>s,\ (k+1)p\le N+s\) for some k.
These inequalities imply \((k-1)p<s\) since \(2p>N\).
Summing these disjoint bands gives E by the prime number theorem.

For \(p>N\) one pole is possible exactly when there is a
carry and \(F_j\) is a unit for some j. The carry range is
\([kp-s,N]\). When it has at least three indices, some
bracket is a unit by
\(F_{j+1}-(j+1)F_j/j=1-C/j\), since two consecutive positive
j below p cannot both equal C modulo p. Shorter nonempty ranges
cost \(O_v(\log N)\) from the divisors of \(N+s,N+s-1\).
The prime weight for \(p>N\) therefore comes from the intervals
\((\max(N,s/k),(N+s)/k]\), which yield
\(H_q+(v-q)/(q+1)\) after division by N. All band sums have
boundedly many terms. At integral v a collapsing band has
zero limiting weight.

For a nonnegative nonzero integer polynomial P of degree at most
N, multiply by one of \(1,x,1-x,x(1-x)\) to obtain an even
degree \(2m\le N+2\) with positive leading coefficient. The
new polynomial is bounded above by P on the interval. Subtract
its leading coefficient times the square of the monic degree m
orthogonal polynomial for \((1-x)^{s-2}\). The remainder has
degree below \(2m\) and nonnegative values at the m nodes, hence
nonnegative integral by Gaussian quadrature. For m zero use the
constant directly. The shifted Jacobi squared monic norm gives
\[
 \int_0^1 P W_{s,\gamma}\,dx\ge
 \frac{c_s/2}{(2m+s-1)\binom{2m+s-2}m^2}.
\]
Indeed the Jacobi polynomial is
\((m!(1-x)^{s-2})^{-1}(d/dx)^m[x^m(1-x)^{m+s-2}]\).
The leading coefficient in absolute value follows by comparing
highest powers, and integrating against \(x^m\) by parts gives
the stated monic norm. The denominator increases in m.

By Stirling's formula the exponential cost of this lower bound
is at most
\[
 F(v)=(2+2v)\log(2+2v)-(1+2v)\log(1+2v).
\]
On \([0,1]\), \(G-F\) is minimized at
\(v=1/(2(\sqrt e-1))-1/2\) by differentiation, with value
\(1/2+\log(\sqrt e-1)>0.067\). For \(v\ge1\),
\(G(v)-\log(1+v)\) is nondecreasing by the slope on each
unit interval and starts at \(5/2-\log 2\).
Also \(F(v)\le1+\log(2+2v)\) by integrating \(1+\log x\)
over \([1+2v,2+2v]\). This gives \(G-F\ge3/2-2\log2\)
there. In particular, under the rationality assumption the
cleared integral grows at least as \(\exp(0.067N)\) eventually
for every \(s=O(N)\), by taking convergent subsequences of
\(s/N\). This bound concerns clearing all monomials at once.

### Individual Bernstein weights after full reduction

Take \(P=x^{L-1}(1-x)^{D-u}\), where \(u=s-1\ge1\),
\(L\ge1,\ D\ge u\). For \(\Delta=uL-D\ne0\) the root of
\(\int P W_{s,r}=0\) as an equation in r is
\[
 R=H_{L-1}-H_{D-1}+H_u+\frac{s+c_s(L+D)}{\Delta}.
\]
Indeed dividing the integral by the beta integral \(B(L,D)\)
gives \(\Delta(R-r)/(L+D)\) by differentiation. When
\(\Delta=0\) the integral is independent of r.

Every sequence of these fractions tending to gamma satisfies
\[
 D\sim uL,\qquad u,L\to\infty,\qquad
 \log\operatorname{den}(R)\sim D,\qquad
 \operatorname{den}(R)|R-\gamma|\to\infty.
\]
First, on \(y=sx\le1\) the corrected bracket at gamma is at
least \((1-y)^2-(1-y)/u+1/(2u^2)\), which is at least
\((\sqrt2-1)(1-y)/u\). For \(y>1\), \(h_s(x)\ge\log y\).
On \(1<y<2\) use \(\log y\ge(y-1)/2\) and the positive
correction. Beyond two use \(\log y\ge\log2\). Integration
and the triangle inequality therefore give
\(|R-\gamma|\ge(\sqrt2-1)/u\), forcing u to grow.

If L stays fixed and \(\Delta>0\), then
\(H_{D-1}-H_u\le\log L\) and the last fraction exceeds
\(1/L\), so \(R>H_L-\log L>\gamma\) with fixed separation.
If \(\Delta<0\), then \(R\le H_{L-1}-H_{uL}+H_u\)
has limiting upper bound \(H_{L-1}-\log L<\gamma\).
Hence L grows too. The harmonic combination now equals
\(\gamma+\log(uL/D)+o(1)\), and the correction has the
same sign as the logarithm. This forces \(D\sim uL\).

For any fixed \(\eta>0\) every prime \(\eta D<p<D\)
eventually exceeds both L and u. The term \(H_{D-1}\)
has a simple pole there because its scaled residue is
\(H_{\lfloor(D-1)/p\rfloor}\), belonging to a finite set
of nonzero rationals. Excluding primes dividing \(2u\Delta\)
costs \(O(\log D)\) in log weight. The prime number theorem
and then \(\eta\downarrow0\) give the lower denominator rate.
The least common multiple through D times \(2u^2|\Delta|\)
gives the matching upper bound. Combining with the distance
estimate proves the last assertion.

### Combining nearby Bernstein weights

Keep the preceding P and multiply it by any nonzero integer
polynomial Q nonnegative on \([0,1]\). Let \(M=\max(L,D)\)
grow, \(d=\deg Q=o(M)\), and suppose the log maximum absolute
coefficient is \(o(M)\). Suppose the coefficient of r in the
integral is nonzero and its root R tends to gamma. Then
\[
 u\to\infty,\quad L=o(D),\qquad
 R=H_{L-1}-H_{D-1}+H_u+Z,\qquad
 \log\max(|\operatorname{num} Z|,\operatorname{den} Z)=o(D).
\]
The pointwise estimate from the preceding section forces u to
grow. If \(L\ge\epsilon M\) on a subsequence, under the measure
\(x^{L-1}(1-x)^{D-1}Q(x)\,dx\) the mass on \([1/3,2/3]\)
is at least \(\exp(-O(M))\). Indeed after mapping that interval
to the unit interval, the leading coefficient has absolute
value at least \(3^{-d}\), so the same Legendre argument applies.
For a sufficiently small fixed positive \(\delta\), the mass
below \(\delta\) is at most \(\delta^L\exp(o(M))\), exponentially
smaller. Above \(\delta\), \(sx-1>0\) and
\(h_s(x)\ge\log u-O_\delta(1)\) at gamma. The ratio of the
integral of the corrected bracket to the absolute integral of
the slope therefore grows without bound. This contradicts
\(R\to\gamma\), proving \(L=o(D)\).

For the height bound write \(Q=\sum a_i x^i\) and
\(w_i=a_i (L)_i/(L+D+1)_i\) using rising factorials. Then
\[
 Z=\frac{\sum_i w_i[(\Delta+ui)(H_{L+i-1}-H_{L-1})
                       +s+c_s(L+D+i)]}
          {\sum_i w_i(\Delta+ui)}.
\]
A common denominator for the \(w_i\) divides
\(\binom{L+D+d}d\,\mathrm{lcm}(1,\ldots,d+1)\).
Indeed multiplying the rising factorial quotient by that
binomial gives
\(\binom{L+i-1}i\binom{L+D+d}{d-i}/\binom di\).
Every \(\binom di\) divides the indicated lcm by the factorial
valuation formula. These common denominators have logarithm
\(o(D)\) by the binomial bound and prime number theorem.
The harmonic increments have common denominator dividing the
lcm through \(L+d=o(D)\). The sums have absolute values at most
\(\exp(o(D))\), proving the height claim even after division.

In particular
\[
 \log\operatorname{den}(R)\ge
 D-\max(u,D/2)-o(D).
\]
All primes strictly between the maximum and D occur in
\(H_{D-1}\) with one pole and avoid the other harmonic terms.
Only divisors of the denominator of Z can interfere. Hence a
sequence with \(\operatorname{den}(R)|R-\gamma|\to0\) in this
class requires \(D-u=o(D)\). If \(u=o(D)\) the earlier full
rate \(\log\operatorname{den}(R)\sim D\) holds by taking all
fixed positive prime fractions below D.

### A denominator bound at the primes dividing u

For any nonzero nonnegative integer polynomial P of degree m
and coefficient height H, let R be the root of the corrected
integral if the slope is nonzero. Write \(P(1-y)=\sum b_j y^j\)
and set
\[
 e=\begin{cases}1&P(1)>0,\\0&P(1)=0,\end{cases}\qquad
 A=\begin{cases}P(1)&e=1,\\
 \int_0^1P(x)/(1-x)\,dx&e=0.\end{cases}
\]
In both cases A is positive. With \(J=\mathrm{lcm}(1,\ldots,m+1)\)
we have
\[
 \operatorname{den} R\ \ge\
 \frac{u^{2+e}}{J^{2(2+e)}|\operatorname{num} A|^{2+e}}.
\]
In particular \(m+\log H=o(\log u)\) implies
\(\operatorname{den} R\ge u^{2+e-o(1)}\). Indeed
\(\operatorname{den} A\mid J\) and
\(A\le2^{m+1}H\).

For \(p\mid u\) put \(a=v_p(u), l=v_p(J)\) and
\(h=v_p(\operatorname{num} A)\). The claim at p is automatic
if \(a\le2l+h\). Otherwise, write \(P(x)=\sum d_j x^j\),
\(B_j=j!/\prod_{i=1}^{j+1}(u+i)\). Then
\(v_p(B_j)=-v_p(j+1)\ge-l\). The moment formula gives
\[
 R\,S=T+\frac{1}{2u^2}\sum_{j=0}^m\frac{b_j}{u+j},
\quad S=\sum d_j j B_j,\qquad
 T=\sum d_j B_j[1+jH_j+(j+1)/u].
\]
Thus \(v_p(S)\ge-l,\ v_p(T)\ge\min(-2l,-a)\).
Multiplying the sum of \(b_j/(u+j)\) by \(u^e\) gives A
up to a term of valuation at least \(a-2l\), by subtraction
term by term. Its valuation after multiplication is therefore
\(v_p(A)\le h\). The correction strictly dominates T, giving
\[
 -v_p(R)\ge(2+e)a-h-l\ge(2+e)(a-2l-h).
\]
Multiplication over the primes dividing u proves the result.

## Resolution for all nonnegative polynomial weights

For every nonzero real P of degree at most m nonnegative on
the unit interval, whenever the root R exists,
\[
 |R-\gamma|\gg \max\left\{\frac1u,
       (1+m+m^2/s)^{-1/2}\right\}\gg (m+1)^{-2/3}.
\]
All constants are absolute. The first bound in the maximum
was proved pointwise. For the second, normalize
\((1-x)^{u-1}P(x)\,dx\) to a probability measure and put
\(y=sx\). Its density on \([1/2,3/2]\) is
\(O(\sqrt{1+m+m^2/s})\).

Indeed P is a sum of terms \(x^a(1-x)^b f(x)^2\) with
\(a,b\in\{0,1\}\) and total degrees at most m. Factor over
the reals, absorbing even roots into squares, writing positive
quadratics as sums of two squares, and nonnegative linear
factors as combinations of x and \(1-x\) with nonnegative
coefficients. Thus it suffices to prove the density estimate
for each term. In the y variable use
\(w=y^a(1-y/s)^{u-1+b}\), \(g(y)\) proportional to \(f(y/s)\),
and \(\int_0^s g^2w=1\). Then
\[
 \int_0^s y(1-y/s)(g')^2w\,dy
 \le m(m+a+u+b)/s .
\]
In fact the operator \(-w^{-1}(y(1-y/s)w g')'\) is symmetric
on polynomials by integration by parts. It preserves degree
filtrations with diagonal \(j(j+a+u+b)/s\). On the specified
interval both w and \(y(1-y/s)\) are bounded above and below
by positive constants uniformly in s. Integrate \(2gg'\)
from a point with bounded \(g^2\) and apply Cauchy–Schwarz.
This gives the asserted density bound.

Set \(\rho=c(1+m+m^2/s)^{-1/2}\) for an absolute c sufficiently
small. At least half the mass is outside \(|y-1|<\rho\).
There the corrected bracket is \(\gg \rho|y-1|\) by the same
pointwise bounds as before (below one use
\(v^2-v/u+1/(2u^2)\ge v^2/2\) for \(v=1-y\)).
The absolute first moment outside is at least \(\rho/2\), and
the one inside at most \(\rho/2\). Division by the absolute
slope proves the second bound. Splitting at \(s=(m+1)^{2/3}\)
gives the last inequality.

### Sharpness with integer coefficients

Both sides of gamma are attained to within \(O(m^{-2/3})\).
Take \(s=\lfloor m^{2/3}\rfloor\), \(M=\lfloor m/3\rfloor\),
\(\sigma=\sqrt s/M\), \(y_0=1\pm A\sigma\) for a sufficiently
large fixed A. Use \(y=s(1-\cos\theta)/2\) and let \(\theta_0\)
correspond to \(y_0\). Set
\[
 K(t)=\left(\frac{\sin(Mt/2)}{M\sin(t/2)}\right)^6,\qquad
 P(x)=K(\theta-\theta_0)+K(\theta+\theta_0),\quad x=y/s .
\]
This even trigonometric polynomial has degree \(3(M-1)\) in x.
One can take \(y_0\) rational within \(\sigma/10\) of the
indicated value. The cosine coefficients of K are rational by
the finite geometric sum, and \(\cos(j\theta_0)\) is rational
by the Chebyshev recurrence. Clearing coefficients preserves R.

With \(d\mu=P(y/s)(1-y/s)^{s-2}dy\), the mass is
\(\gg\sigma\) by the interval \(|\theta-\theta_0|\le1/M\).
On \([1/2,2]\) one has \(P\ll(1+|y-y_0|/\sigma)^{-6}\)
by the sine bound and \(dy/d\theta\asymp\sqrt s\).
The second summand obeys the same bound since the circular
distance of the sum is at least the absolute difference.
Off this interval \(P\ll\sigma^6\), since the angular distance
is at least a fixed multiple of \(1/\sqrt s\).
All moments through order two of this tail, even with an extra
factor \(|h_s(y/s)|\) at gamma, are \(O(\sigma^6)\). Indeed
\(h_s(y/s)=\log y-\log(1-y/s)+O(1/s)\), and
\((1-y/s)^{s-2}(1+|\log(1-y/s)|)\ll e^{-y/2}\)
for large s. Thus after normalization the absolute moments of
\(y-y_0\) of orders one and two are \(O(\sigma)\) and
\(O(\sigma^2)\), with constants independent of fixed A once
\(y_0\in[3/4,5/4]\). The mean of \(y-1\) has the prescribed
sign and magnitude \(\gg\sigma\). The mean corrected bracket
at gamma is \(O_A(\sigma^2)\) by the bounded derivative of
\(h_s(y/s)\) in y on \([1/2,2]\) and \(1/s=O(\sigma)\).
Taking the ratio proves the two estimates.

### Recentering by a finite rational sum

There is a different family with resolution
\(\asymp\sqrt{\log m}/m\). For \(m\ge4\) take
\(u=\lceil\log_2 m\rceil+2,\ s=u+1\). Set
\[
 a_u=\frac1{2u}-\sum_{j=1}^{u-1}\frac{B_{2j}}{2j u^{2j}},
 \qquad \epsilon=2^{-u}.
\]
Then \(|H_u-\log u-\gamma-a_u|\le\epsilon\).
Indeed in the harmonic Binet remainder
\(2\int_0^\infty t/((u^2+t^2)(e^{2\pi t}-1))\,dt\)
expand the reciprocal by the finite geometric identity. The
absolute remainder is bounded by
\[
 \frac{|B_{2u}|}{2u\,u^{2u}}
 =\frac{2(2u-1)!\zeta(2u)}{(2\pi u)^{2u}}
 \le 4\pi^{-2u}\le2^{-u}.
\]
Use the bracket
\[
 (sx-1)(h_s(x)-a_u)+2\epsilon^2
\]
in place of the original one. At gamma, for \(0<y=sx\le2\)
the bracket is at least
\((y-1)^2/2-\epsilon|y-1|+2\epsilon^2
\ge (y-1)^2/4+\epsilon^2\)
by the derivative bound in y. For \(y>2\) it is at least
\((y-1)(\log2-\epsilon)\).
The preceding density argument gives the lower bound
\(\gg\sqrt{\log m}/m\). The cosine construction gives the
matching upper bound in each direction since now
\(\epsilon=O(1/m)\), and the tail estimates are unchanged.
The rational inputs have log denominators \(O(u\log u)\)
by the von Staudt–Clausen denominator formula, or by multiplying
the series coefficients by a common factorial. These estimates
do not give small reduced denominators of the roots.

### Constant adjustments and the remaining arithmetic issue

Let \(R_-<\gamma<R_+\) be the two roots from the construction,
\(w=R_+-R_-\to0\). In either bracket family the integral for
the constant polynomial one has zero slope and positive rational
value B, by the degree-zero moment calculation. For P whose
integral is \(S(R-r)\), replacing P by \(P+t\) with \(t\ge0\)
changes the root to \(R+tB/S\). Thus every rational in
\([R_+,R_++w]\) or \([R_--w,R_-]\) is realized by some
nonnegative integer polynomial after clearing coefficients.

Let q be the least denominator in either chosen outer interval.
If \(\gamma=a/b\) is reduced, \(qw\ge1/(2b)\) since the interval
avoids gamma and lies within \(2w\) of it. Conversely if gamma
is irrational, \(qw\to0\) for each choice. For the upper side,
write \(\delta=(R_+-\gamma)/w\in(0,1)\). Given small fixed
\(\eta>0\), take integers k with \(kw\in[\eta,5\eta/4]\).
The intervals \([kw\delta,kw(\delta+1)]\) share an interval
of length at least \(3\eta/4\) inside \([0,1]\).
The fractional parts of \(-k\gamma\) in this consecutive block
hit it eventually. Indeed a sufficiently long initial segment
is an \(\eta/4\)-net by density and each translate is too.
This gives \(qw\le5\eta/4\). Use \(k\gamma\) for the lower side.
Thus obtaining the needed saving through this free constant
alone already requires an irrationality argument.

At \(m=384\) the raw fractions from gamma_compact_moments.py
have denominators of 3829 and 3836 bits. The respective outer
intervals admit \(2/5\) and \(2/3\), but the products of
denominator and width are about 0.796 and 0.477.

## Translation costs for the Laplace moments

The [period estimates, introduction](https://raw.githubusercontent.com/openai/math/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex)
compare translated evaluations on finite quotients of a lattice.
Their geometric construction supplies comparison maps at conjugate
points. For the exponential integral the [normalized Laplace
moments](euler-mascheroni-exponential-period.md#the-comparison-factor-for-the-entire-laplace-tower)
are unchanged by translating the boundary constant.

For the unnormalized moments there is an exact cost calculation.
On the lattice of degree at most d polynomials put \(T_r f(X)=
f(X+r)\), \(r=a/b\) reduced. At a prime p write \(h=v_p(b)\).
Relative to the original lattice the ordered elementary exponents
of \(T_r\) are
\[
 (2j-d)h,\qquad 0\le j\le d.
\]
Indeed homogenizing to degree d identifies it with the d-th
symmetric power of the two-dimensional shear. That shear has
minimum entry valuation \(-h\) and determinant one, hence
elementary exponents \(-h,h\). Its integral invertible factors
remain integral invertible on the symmetric power. The transpose
on the moment vector has the same exponents. In particular
the index of the intersection of the original and translated
lattices in either one is
\[
 b^{\lfloor(d+1)^2/4\rfloor}.
\]
For an arbitrary additive translation group at this level the
overlap index for two rational translates depends only on the
reduced denominator of their difference, by applying the
inverse of the first translation. Simultaneous translation by
any rational number keeps all pairwise indices fixed.

If gamma were rational, its denominator could be absorbed at
this cost. A bound allowing an arbitrary fixed multiple of
\(d^2\) in the logarithm of the index is therefore compatible
with every fixed denominator. Furthermore, translating the
evaluation vector of \((1,\gamma,\ldots,\gamma^d)\) formally
does not prove that these translates occur at conjugate points
of the actual comparison problem. The arithmetic realization
of the translated rows remains a required separate step for
this strategy.

### Translated evaluation lattices

Fix a prime p. In the dual of the degree d polynomial space
over the p-adics, let \(\Lambda_z\) be the lattice generated
by evaluations at \(z,z+1,\ldots,z+d\). It also contains
evaluations at every point of \(z+\mathbb Z_p\), by Newton
interpolation. Write \(f(j)=v_p(j!)\). For \(z\in\mathbb Z_p\)
the lattices \(\Lambda_0,\Lambda_z\) agree. For \(v_p(z)=-h<0\)
their ordered relative elementary exponents are exactly
\[
 (2j-d)h+f(j)-f(d-j),\qquad 0\le j\le d.
\]

Indeed in the basis \(\binom Xj\) the original evaluations
give a unitriangular matrix. The translated matrix equals
that matrix times \(C_{ij}=\binom z{j-i}\), zero below the
diagonal. Normalize an entry by multiplying by \(j!/i!\).
The result is \(\binom ji z^{\underline{j-i}}\) with integral
polynomial coefficients. For a minor with k rows I and k
columns J its valuation before normalization is therefore at
least
\[
 \sum_{i\in I}(hi+f(i))-\sum_{j\in J}(hj+f(j)).
\]
This is minimized by the first k rows and last k columns.
For those indices the determinant of the normalized polynomial
matrix has leading coefficient one since the determinant of
\(\binom ji\) is the Vandermonde on k successive integers
divided by \(\prod_{i<k}i!\). The leading term dominates at z.
Successive differences of the minimal valuations give the formula.

In particular the log-base-p index of the intersection in
either evaluation lattice is
\[
 \left(h+\frac1{p-1}\right)\left\lfloor(d+1)^2/4\right\rfloor
 +O_p(d\log(d+1))
\]
when \(h>0\), by the factorial valuation formula. For two
orbits with common step t one substitutes the difference of
their origins divided by t for z, by an affine coordinate change.
This computation gives the exact extra cost of passing from a
single translated monomial lattice to two evaluation lattices.

### The common p-adic boundary of the two normalizations

Work over the completed algebraic closure of the p-adics with
\(|p|=1/p\) and \(\rho=p^{-1/(p-1)}\). The regular part at zero
and the formal decaying part at infinity are
\[
 Z_c(x)=e^x(F(x)-c)=\sum_{n\ge0}(H_n-c)x^n/n!,
 \qquad B(x)=\sum_{n\ge0}(-1)^n n!x^{-n-1}.
\]
They converge respectively on \(|x|<\rho\) and \(|x|>\rho\).
For every fixed c both Gauss norms become unbounded as the
radius tends to \(\rho\) from the corresponding side.
At \(n=p^j\) the normalized coefficient of \(Z_c\) has norm
\[
 |(H_n-c)/n!|\rho^n=p^{j-1/(p-1)}
\]
for large j since the last harmonic term dominates. For B,
at \(n=p^j-1\) the corresponding norm is
\(p^{j+1/(p-1)}\) by Legendre's formula.

More precisely at radii \(\rho p^{\mp t}\), respectively,
both norms are \(\asymp_{p,c}1/t\) as \(t\downarrow0\).
For the lower bound take \(p^j\le1/t<p^{j+1}\). For the
upper bound the normalized coefficients at the boundary are
\(O_{p,c}(n+1)\) by the harmonic denominator bound and the
number of base p digits. Maximize \((n+1)p^{-tn}\).

Consider a polynomial in \(Z_c\) of positive degree d with
coefficients rational in x and \(e^x\) on the inner side,
with nonzero leading coefficient as a function. Its Gauss
norm grows as \(t^{-d}\) up to positive constant factors.
Indeed \(e^x\) has Gauss norm one, each nonzero polynomial
coefficient in x and \(e^x\) is bounded above and bounded
below using any one nonzero Taylor coefficient, and the
quotient rule gives the same for rational coefficients.
Multiplicativity now makes the highest term uniquely dominant.
Likewise a degree d polynomial in B with rational coefficients
in x has the same growth on the outer side.

In particular neither polynomial admits a meromorphic extension
given by a quotient of analytic functions on a closed annulus
straddling \(\rho\). The Gauss norm of such a quotient would
be bounded near the interior radius \(\rho\), by uniform Laurent
convergence and one nonzero coefficient of the denominator.
This rules out a direct annular identification by polynomial
operations at a fixed prime. It does not exclude rescaling by
Frobenius or comparison in another realization.

In fact let K denote the field of fractions of analytic germs
on annuli containing the boundary circle, restricted to either
side as appropriate. Every nonzero element has Gauss norm
bounded above and away from zero near the boundary, using the
same Laurent argument for numerator and denominator. Consequently
\(Z_c\) on the inner side and B on the outer side are each
transcendental over K by dominance of the highest power.
On the inner side \(e^x\) is algebraic over K because
\((e^x)^p=e^{px}\) converges past the circle. Thus \(Z_c\)
is even transcendental over \(K(e^x)\). Any nonconstant rational
function of \(Z_c\) over that field is again transcendental
over K by transitivity, and the analogous statement holds
for B over K. This includes invertible fractional linear changes
of the two slopes.

### Comparing the slopes after a Frobenius pullback

Take \(\phi=-\lambda x^p/p\) with \(|\lambda-1|_p<1\), and
\(f_\lambda=\exp(x-\phi)\) as a formal series. It extends
past radius \(\rho\) by the [Artin–Hasse estimate](euler-mascheroni-exponential-period.md#a-dwork-matrix-on-the-boundary-quotient)
for \(\lambda=1\) and the extra factor
\(\exp((\lambda-1)x^p/p)\).
On the outer side define
\[
 U_\lambda=f_\lambda B(\phi)-p B(x).
\]
This extends to a disk of radius larger than \(\rho\).
Indeed \((D-1)U_\lambda=p(1-f_\lambda)/x\), since
\(\phi'/\phi=p/x\). The coefficient of \(x^{-1}\) on the
left forces the corresponding Laurent coefficient of U to
vanish, and descending induction does the same for every
negative power. On the inner side \(f_\lambda Z_c(\phi)-pZ_c\)
satisfies the same differential equation. Their difference
therefore gives the exact identity
\[
 f_\lambda Z_c(\phi)-pZ_c(x)
 =U_\lambda(x)+((p-1)c-U_\lambda(0))e^x.
\]
Consequently agreement across the circle in this normalization
selects exactly \(c=U_\lambda(0)/(p-1)\). Taking the constant
term of the outer formula gives the convergent factorial sum
\[
 U_\lambda(0)=\sum_{j\ge0}(-1)^j j!(-p/\lambda)^{j+1}
 [x^{p(j+1)}] f_\lambda .
\]
Differentiating the outer expression gives
\(\lambda\partial_\lambda U_\lambda=-f_\lambda\), since
\(B'-B=-1/x\). These operations are analytic in the parameter
on each closed subdisk \(|\lambda-1|\le r<1\) by uniform
convergence on a common thin outer annulus. In particular
\[
 U_\lambda(0)=U_1(0)-\log_p\lambda .
\]
For \(\lambda\in1+p^2\mathbb Z_p\) the selected constants fill
an entire translate of \(p^2\mathbb Z_p\) by the logarithm and
exponential series. This supplies actual local variation.
The change of leading coefficient of the pullback changes the
logarithmic normalization. Identifying all these values with
the same real boundary constant would contradict the formula.

### Comparing identical rational lifts at the two places

Choose \(\lambda=1-p^2\) and \(a=-\lambda/p>0\), so
\(\phi=ax^p\). At the real place take the actual positive-ray
solution \(B_\infty(x)=e^x E_1(x)\) with the factorial expansion.
Then
\[
 U_{\lambda,\infty}=e^x(E_1(ax^p)-pE_1(x)),\qquad
 U_{\lambda,\infty}(0)=(p-1)\gamma-\log a .
\]
The logarithmic singularities cancel since
\(E_1(x)=-\log x-\gamma+F(x)\). At the p-adic place normalize
\(\log_p p=0\), so \(\log_p a=\log_p\lambda\).
After adding the respective logarithms of a, the constants
are precisely \((p-1)\gamma\) and \(U_1(0)\).

Here \(U_1(0)\in p\mathbb Z_p\). To check this from the disk
solution, write \(f_1=\sum f_jx^j\). Multiplying the coefficient
recurrence for \((D-1)U_1=p(1-f_1)/x\) by factorials and
telescoping gives \(U_1(0)=p\sum_{j\ge1}(j-1)!f_j\), since
the disk extends past \(\rho\). To see integrality directly,
the identity \(e^xf_1(-x)=\exp(-x^p/p)\) for odd p at
degree \(m=p^r\), multiplied by \(m!\), gives
\[
 1+\sum_{j=1}^m(-1)^j f_j m^{\underline j}
 =-\prod_{\substack{1\le i\le m\\p\nmid i}}i .
\]
The product is \(-1\bmod p^r\) by pairing inverses. Subtract
one and divide by m. The terms are bounded in p-adic norm by
\(|f_j(j-1)!|_p\to0\) and converge individually to
\(-f_j(j-1)!\). This suffices for all odd primes.

Thus a nonzero rational q can satisfy the corrected p-adic
identity \((p-1)q=U_1(0)\) only at primes dividing its numerator.
Even a transfer modulo p at infinitely many odd primes from
the corrected real equality would suffice. The real equality
specifies the positive-ray solution while the local equality
specifies the overconvergent disk solution. The calculations
give no implication from the first boundary condition to the
second. This recovers the [local stability obstruction](euler-mascheroni-exponential-period.md#a-dwork-matrix-on-the-boundary-quotient)
directly from the two analytic germs.

### Finite Taylor detection

For \(p\ge5\) and \(\lambda=1-p^2\) define the rational jets
\[
 C_n(q)=n![x^n]\big(f_\lambda Z_q(\phi)-pZ_q(x)\big)
 =(p-1)q-p\sum_{j=1}^n(j-1)![x^j]f_\lambda .
\]
The coefficient recurrence proves the equality. For p-integral q,
\[
 C_n(q)\equiv(p-1)q\pmod p\quad(n\ge0),\qquad
 C_n(q)\equiv(p-1)q-pW_p\pmod{p^2}\quad(n\ge p)
\]
where \(W_p=((p-1)!+1)/p\).

Indeed \(f_\lambda=f_1\exp(-p x^p)\), and the Artin–Hasse
bound above gives \(v_p([x^j]f_\lambda)\ge
-j(2+1/(p-1))/p^2\). For \(j\le p\) this exceeds \(-1\).
For \(j>p\) the valuation after multiplication by \((j-1)!\)
is positive since \(\lfloor(j-1)/p\rfloor\ge j/(2p)\).
Thus modulo \(p^2\) only terms through p matter. The sum through
p multiplied by p is \(pH_{p-1}+1+\lambda(p-1)!\), as required.
The local logarithmic correction \(\log_p\lambda\) vanishes
modulo \(p^2\). In particular increasing the jet order leaves
the modulo p test exactly equivalent to \(q=0\bmod p\).

### Real growth in every short block of jets

Fix p and put \(b=p^2-1,\ \alpha=1-1/p,\ M_n=b^{n/p}(n!)^\alpha\).
For every fixed real q,
\[
 \log\max_{0\le i\le p}|C_{n-i}(q)|
 =\log M_n+O_{p,q}(n^{1/p}).
\]
To see this let \(g_j=j![x^j]\exp(x-bx^p/p)\). Differentiation
gives integer initial values \(g_0=\cdots=g_{p-1}=1\) and
\[
 g_j=g_{j-1}-b(j-1)^{\underline{p-1}}g_{j-p}.
\]
For \(v_j=g_j/M_j\) the two recurrence coefficients are
\(b^{-1/p}j^{-\alpha}\) and
\(-\prod_{i=1}^{p-1}(1-i/j)^{1/p}\). Thus on p successive
entries of v each update is a signed cyclic permutation plus a
matrix of norm \(O_p(j^{-\alpha})\). All updates are invertible,
and the inverse has norm at most \(1+O_p(j^{-\alpha})\)
for large j by the geometric series. Multiplying both bounds
gives \(\log\max_{0\le i<p}|v_{n-i}|=O_p(n^{1/p})\).
The displayed claim follows by
\(C_j-C_{j-1}=-p g_j/j\) for the lower bound and summing
for the upper bound. Replacing any of the last p scales by
\(M_n\) costs \(O_p(\log n)\) in the logarithm.

When q is rational the common denominator through n divides
\(\operatorname{den}(q)\operatorname{lcm}(1,\ldots,n)\).
Even at the real boundary constant the short blocks have
factorial growth. The decay of the solution on the positive
ray therefore cannot be used as uniform smallness of these jets.

### Fixed polynomial combinations of consecutive jets

Let \(Y_n=\sum_{i=0}^k h_i(n)C_{n+i}(q)\) with fixed real
polynomials whose sum is nonzero as a polynomial. This condition
means that the dependence on q survives. There is a fixed L
depending on the combination and p such that
\[
 \log\max_{|j-n|\le L}|Y_j|=\log M_n+O(n^{1/p})
\]
for every fixed q. The upper estimate follows immediately from
the block bound. For the lower estimate write
\(G=\sum C_n(q)x^n/n!\), \(D=d/dx\), \(f=f_\lambda\).
The generating function of Y is
\[
 Y=\sum h_i(xD)D^iG=R G+S f+T
\]
with rational functions R,S,T by the equations
\(G'=G+p(1-f)/x\), \(f'=(1-bx^{p-1})f\).
The coefficient R is nonzero since the q term is
\((p-1)q e^x R\), whose coefficients after factorial scaling
are \((p-1)q\sum h_i(n)\). Apply \(D-1-R'/R\).
The remaining coefficient of f is
\[
 R\left((S/R)'-bx^{p-1}(S/R)-p/x\right).
\]
It is nonzero because a rational function regular at zero cannot
produce the required simple pole, and one with a pole gives
a pole of higher order. Clear denominators to obtain
\(U Y'+VY=A f+B\) with polynomials and \(A\ne0\).

For \(a=\deg A\), each of the p consecutive normalized
coefficients \(j![x^j](A f)/M_j\) through n is
\[
 A_a b^{-a/p} (j^{\underline a})^{1/p} v_{j-a}
 +O\left(n^{(a-1)/p}\max_{0\le l<p}|v_{n-a-l}|\right).
\]
Indeed only finitely many consecutive updates are involved
in the lower degree terms and their norms stay bounded. Choose
j maximizing the displayed leading v. The lower terms are
smaller by \(O(n^{-1/p})\) relative to the leading term.
The block bound for v gives the claimed lower bound after
dividing by a fixed power of n to account for U and V. Thus
increasing the number of jets with a fixed recurrence of this
type cannot produce uniformly small values. Isolated indices
and combinations of growing complexity remain outside the result.

### Exact separation of the growing integer part

For the same \(p\ge5\), a different operation removes the large
part of each jet individually. For rational x write \([x]_p\)
for the unique number in \([0,1)\cap\mathbb Z[1/p]\) such
that \(x-[x]_p\) is p-integral. One has
\[
 C_n(q)=(p-1)q-pH_n+[pH_n]_p+I_n,\qquad I_n\in\mathbb Z.
\]
At primes other than p, \((g_j-1)/j\) is integral because
its k-th contribution for \(1\le k\le j/p\) is
\[
 (-b/p)^k\binom{j-1}{pk-1}\frac{(pk-1)!}{k!}.
\]
Thus \(C_n(q)-(p-1)q+pH_n\in\mathbb Z[1/p]\). At p the
finite Taylor calculation proves \(C_n(q)-(p-1)q\) is integral,
which proves the formula. For example at \(n=2p<p^2\) the
projection is zero, whereas \(H_{\lfloor n/p\rfloor}=3/2\).
The exact correction can be computed with modular inverses:
for \(p^d\) the p-part of the reduced denominator of \(pH_n\),
write \(pH_n=A/(p^d B)\). Take the least nonnegative residue
of \(A/B\bmod p^d\) and divide by \(p^d\).

In particular, for \(p\le n<p^2\) and \(q=\gamma\) the part
remaining after removal of \(I_n\) equals
\(-\gamma-p\log n+O(p/n)\). At equal order n, a linear
combination of such parts with weights \(w_p\) satisfying
\(\sum p w_p=0\) is identically \(-q\sum w_p\) for **every**
q. Thus eliminating the common logarithm this way eliminates
the entire harmonic input as well.

### Reduced denominators at isolated indices

For fixed p and rational q let \(k=k(n)=o(n)\). Allow arbitrary
integer weights \(w_0,\ldots,w_k\) provided
\(W=\sum w_i\ne0\) and \(\log|W|=o(n)\). Then
\[
 \log\operatorname{den}\left(\sum_{i=0}^k w_i C_{n+i}(q)\right)
 =n+o(n).
\]
Fix \(\delta>0\). For primes \(\delta n<\ell\le n\), omit those
for which a multiple of \(\ell\) lies in \((n,n+k]\).
Their total log weight is \(o_\delta(n)\) by the prime number
theorem on the finitely many intervals
\((n/j,(n+k)/j]\), \(j\le2/\delta\). Omit also divisors of W,
at cost at most \(\log|W|\). For each surviving prime the
separation formula gives
\[
 \ell\sum_i w_i C_{n+i}(q)\equiv
 -pW H_{\lfloor n/\ell\rfloor}\not\equiv0\bmod\ell
\]
for large n. The harmonic values form a finite set of nonzero
rationals. Letting \(\delta\downarrow0\) proves the lower bound.
The common denominator through \(n+k\) gives the upper bound.

There is a stronger consequence for ordinary integer linear
forms before q is inserted. Write \(\sum w_i C_{n+i}(x)=
(p-1)Wx+B_n\). Clearing just the reduced denominator of
\(B_n\) multiplies it by \(\exp(n+o(n))\) by the case \(q=0\).
Thus a small nonzero cleared form in gamma at even isolated n
requires \(|(p-1)W\gamma+B_n|\le\exp(-n+o(n))\).
The denominator conclusion by itself does not exclude this.

### Sparsity of small individual jets

Fix p and q. Put \(\kappa=1/(4p^2)\).
For all sufficiently large N at most \(p^2\) indices j in
\([N,N+N^\kappa]\) have \(|C_j(q)|\le M_j^{1/2}\).

Suppose more occur and choose \(p+1\) in the same residue
class modulo p. Write them as n and \(n+p i\) for p distinct
positive i bounded by \(n^\kappa\). Put \(B=-bn^{p-1}\).
The p quantities
\[
 -\frac{n(C_{n+pi}-C_n)}{p B^i}
 =\frac n{B^i}\sum_{l=1}^{pi}\frac{g_{n+l}}{n+l}
\]
are linear combinations of \(g_n,\ldots,g_{n-p+1}\).
The coefficient at \(g_{n-r}\), \(0\le r<p\), is
\[
 \binom{i+r}{r}+O_p((1+i)^{p+1}/n).
\]
To verify this, expand the recurrence backwards, stopping at
the first index at most n. Each step is either a unit step or
a step of length p with multiplier
\(B(1+O_p(i/n))\). With i long steps, the starting offset
must be \(pi-d\), \(0\le d\le r\), and the number of short
steps is \(r-d\). For \(r>0\) the final step must be long,
so there are \(\binom{i-1+r-d}{r-d}\) paths. For \(r=0\)
there is just one. Sum over d and use relative error
\(O_p(i^2/n)\), including the factor \(n/(n+l)\).
With \(i-t\) long steps for \(1\le t\le i\), there are at
most \(pt+r\) short steps. For a fixed number of short steps
the starting offset is determined. The total normalized cost
for this t is at most
\[
 O_p(1)(C_p i)^{pt+r}|B|^{-t}
\]
by counting the possible positions of the short steps and
summing a geometric bound. Summing t gives
\(O_p(i^{2p-1}/n^{p-1})\), within the stated error.

The leading matrix has integral nonzero determinant by the
Vandermonde formula. Perturbing it costs
\(O_p((1+n^\kappa)^{p+1+(p-1)^2}/n)=o(1)\) in determinant.
Thus the inverse has polynomially bounded entries. All left
sides are at most \(M_n^{1/2+o(1)}\) in absolute value, since
moving \(O(n^\kappa)\) indices costs \(O(n^\kappa\log n)\)
in log scale. This bounds all p initial g values by
\(M_n^{1/2+o(1)}\), contradicting their block lower bound.

### A sharper gap by the two dominant saddles

Fix \(p\ge5\) and q. Put
\[
 r=(n/b)^{1/p},\quad \theta=\pi/p,\quad z=r e^{i\theta},
 \quad A_n=\frac{n!\exp(n/p+\Re z)}{r^n\sqrt{2\pi pn}} .
\]
The following expansion detects phase changes even between
consecutive terms in the same residue class:
\[
 -\frac{n C_n(q)}{2p A_n}=
 \Re\left[e^{i(\Im z-n\theta)}
 \left(1+\frac{D(z)+z}{n}\right)\right]+O_p(r^4/n^2),
 \qquad
 D(z)=-\frac p{12}+\frac{p-1}{2p}z-\frac{z^2}{2p}.
\]
Here and below the starting index may depend on q.

For \(g_n\) integrate \(f\) on the circle of radius r. In the
sector at argument \(\theta+t\) the phase after removing the
constant is
\[
 (n/p)(e^{ipt}-1)-int+z(e^{it}-1).
\]
Use \(|t|\le\pi/p\). Outside \(|t|\le\log n/\sqrt{pn}\)
its real part is bounded by \(-c_p nt^2+r|t|\), giving
negligible tails compared with every inverse power of n.
The other sectors centered at \((2j+1)\pi/p\) work identically,
but except for the conjugate sector have an extra
\(\exp(-c_p r)\) relative factor.

With \(y=\sqrt{pn}\,t\), the first three exponent terms are
\[
 -y^2/2+n^{-1/2}i(zy/\sqrt p-\sqrt p\,y^3/6)
 +n^{-1}(-zy^2/(2p)+p y^4/24).
\]
The next term is odd in y. Exponentiating to third order in
\(n^{-1/2}\), the odd terms integrate to zero. The error is
bounded by \(O_p((1+r)^4(1+|y|^{12})n^{-2}e^{-y^2/2})\)
on this window by Taylor expansion, since
\((1+r)(1+\log^3 n)/\sqrt n\to0\).
Using Gaussian moments \(1,3,15\) of orders \(2,4,6\)
gives the stated expansion for \(g_n/(2A_n)\) with D alone.
Now \(A_{n-1}/A_n=(r/n)(1+O_p(r/n))\) and the preceding
phase increases by \(\theta+O_p(r/n)\). The immediately
preceding summand in \(\sum_{j\le n}g_j/j\) adds \(z/n\)
inside the real part. Earlier terms have relative total cost
\(O_p((r/n)^2)\) by the ratio bound and a geometric sum.
This proves the formula.

For a finite numerical check one can include all p sectors,
replacing the real part by half the sum at
\(\theta=(2k+1)\pi/p\), with each summand multiplied by
\(\exp(r(\cos\theta-\cos(\pi/p)))\) and the original scale
unchanged. At \(n=3000,q=3/4\) the absolute normalized errors
for \(p=5,7\) are about \(7.9\cdot10^{-7},5.9\cdot10^{-7}\)
with all sectors, compared to \(0.038,0.226\) with two.

Since \(r^4/n^2=o(r/n)\), the phase
\[
 \Psi(n)=r\sin\theta+\arg(1+(D(z)+z)/n)
\]
must satisfy \(\Psi(n)-n\theta=\pi/2\bmod\pi\) up to
\(o(r/n)\) whenever \(|C_n(q)|\le M_n^{1/2}\). Here the
argument is taken near zero, and Stirling gives
\(\log A_n=\log M_n+O_p(r+\log n)\). For continuous large t,
\(\Psi'(t)\sim\sin(\theta)(t/b)^{1/p}/(pt)\), by differentiation.
Choose a small fixed \(c_p>0\) so the variation on
\([N,N+c_p N^{1-1/p}]\) is below \(\pi/(2p)\).
Two exceptional indices therein must be congruent modulo p,
since otherwise their prescribed phases differ by at least
\(\pi/p\) modulo pi. In the same class even a single step in
the integer variable costs \(\gg_p N^{1/p-1}\) in phase, more
than both allowed errors combined for large N. Thus each such
interval has at most one exception. Summing over dyadic blocks
gives \(O_{p,q}(X^{1/p})\) exceptions through X.

### Two compatible lifts without simultaneous small jets

Let \(m=p+1,\ b_1=p^2-1,\ b_2=m^p b_1\). Both
\(-b_i\equiv1\bmod p^2\) by binomial expansion. Thus both
are allowed parameters \(\lambda\) in the Frobenius formula,
and the two corrected values at zero agree separately at each
place. The saddle expansion applies unchanged with the respective
fixed positive b. Write \(A_{n,i}\) for the corresponding scales.
For every fixed real q and all sufficiently large n,
\[
 \max_{i=1,2}\frac{n|C_n^{(i)}(q)|}{2p A_{n,i}}
 \ge \tfrac12\sin\!\left(\frac{\pi}{2(m+1)}\right).
\]
In fact the two main cosine arguments
\(t_i=(n/b_i)^{1/p}\sin(\pi/p)-n\pi/p\) satisfy
\(t_1-mt_2=n\pi\). If their distances to \(\pi/2+\pi\mathbb Z\)
are \(d_i\), then \(d_1+md_2\ge\pi/2\) since m is even.
The larger absolute cosine is at least the sine displayed
above, and the analytic errors tend to zero. This precludes
simultaneous small values at common large orders, including
for the candidate \(q=\gamma\).
