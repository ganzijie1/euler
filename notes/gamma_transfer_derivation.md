# A coefficient derivation and independent inverse functions

Let \(\mathcal A\) consist of convergent rational-coefficient
germs \(f=\sum f_i z^i\) at zero for which \(i!f_i\) is integral
outside a fixed finite set of primes, uniformly in i. This is
a ring by the divided power product formula. It includes the
exponentials of rational multiples of z. Use the inverse
\(G\) from [the inverse calculation](gamma_inverse_ein.md).

**Claim.** For any finite list of distinct real germs
\(\psi_i\in\mathcal A\) with zero constant term and positive
linear coefficients \(c_i\), all the functions
\[
 U_i=G(\psi_i(z)),\qquad V_i=\exp(U_i)
\]
are jointly algebraically independent over the fraction
field of \(\mathcal A\). In particular this applies to the
arguments \(z e^{-q_i z}\) for distinct rational candidates.

## From local coefficients to a derivation

On the ring generated over \(\mathcal A\) by the displayed
functions define \(\tau f\) by the rule, for each fixed \(j\ge0\),
\[
 [z^j]\tau f\equiv p^2[z^{p+j}] f\pmod p
\]
for all sufficiently large primes. This rule determines each
rational coefficient uniquely if it exists, since a nonzero
rational cannot reduce to zero for infinitely many primes.
The indicated scaled coefficients are integral at those primes.

Every generator has integral coefficients below degree p,
at worst a single denominator p in degree p, and cost at most
two at \(p+j\) for fixed j and p sufficiently large. For
\(\mathcal A\) the cost is at most one throughout this block,
so \(\tau=0\) there. These properties are preserved by products,
with the top denominator contributions from only one factor
at a time. Thus the rule obeys Leibniz whenever the input
derivatives exist.

For G itself the congruence in the inverse calculation with
\(l=1\) gives \(\tau G=-zG'\). For the composite use
\[
 G(\psi)=\sum_{k\ge1}a_k\psi^k .
\]
At degree \(p+j\), terms \(k\le p\) cost at most one since
the \(a_k\) are integral there and only one argument coefficient
can have index at least p. For \(k=p+r,\ 1\le r\le j\)
all argument coefficients used have degree at most \(j+1\).
Modulo p the relevant part of \(\psi^p\) is \(c_i z^p\) by
Frobenius. This proves
\[
 \tau U_i=-c_i U_i V_i,\qquad \tau V_i=-c_i U_i V_i^2 .
\]
For the second formula expand the exponential. Terms with
index at least p have at most a single factorial denominator
p and use only low coefficients of \(U_i\). In the other
terms only a single index above p can contribute, giving
the ordinary chain rule. Thus \(\tau\) exists on the whole
ring and maps it into itself.

## Flow of the derivation

Any polynomial relation with coefficients in \(\mathcal A\)
can be differentiated repeatedly by \(\tau\). Since it kills
the coefficients, all Taylor coefficients of the same
polynomial evaluated on
\[
 G(\psi_i(z)e^{c_i t}),\quad
 \exp(G(\psi_i(z)e^{c_i t}))
\]
vanish in t. The sign is reversed by using \(-\tau\), and
the differential equations follow from \(zG'=G e^G\).
This gives an identity of convergent germs in two variables.
For small positive z the positive real singular times are
\[
 T_i(z)=\frac{-\gamma-\log\psi_i(z)}{c_i}.
\]
They are distinct for all sufficiently small positive z.
Different speeds separate by the coefficient of \(\log z\),
and at equal speeds the germs are distinct.

## Each singular time detects a full pair

For fixed small positive z approach the earliest singular
time T from below. Put \(w=G(\psi_i(z)e^{c_i t})\) for its
index i. Then \(w\to+\infty\) and
\[
 c_i(T-t)=E_1(w)=e^{-w}H(w),\qquad
 H(w)\sim\sum_{k\ge0}(-1)^k k!w^{-k-1}.
\]
The expansion to every finite order follows by geometric
division in the integral for H. Its formal sum is transcendental
over \(\mathbb C(w)\) since algebraic Laurent series at infinity
converge in a punctured neighborhood, whereas the factorial
series diverges.

In a proposed relation write the coefficients of \(w^a e^{bw}\)
as convergent power series in \(c_i(T-t)\). All other pairs are
regular at T. If any coefficient is nonzero, take the largest
\(b-k\) occurring with nonzero scalar coefficient at Taylor
order k. After factoring out \(e^{(b-k)w}\), the terms at this
level form a nonzero polynomial in \(w,H(w)\) because a triple
\((a,k,b-k)\) determines the original indices. The polynomial
has a nonzero leading power in its Laurent asymptotics by the
formal transcendence just proved. All lower levels together
are exponentially small times a fixed polynomial bound, by
the convergent Taylor expansions. This contradicts vanishing.

Hence all coefficient germs in the other pairs vanish, and
they continue back to \(t=0\) and forward to the next singular
time. Repeating shows every original coefficient at this z is
zero. The argument works for every sufficiently small positive
z, proving joint independence after clearing any denominators.

The argument detects distinct moving singularities without
determining the absolute time \(-\gamma\). In particular,
algebraic independence of these functions does not establish
irrationality of their common normalization constant.

## The direct boundary test and an explicit counterexample

The same rule applies to \(F(az)=\operatorname{Ein}(az)\)
for positive rational a. Exactly the term of degree p
survives at depth two in the first block, giving
\(\tau F(az)=-a\) by Wilson and Fermat. The logarithm
\(\log(1+az)\) is in \(\mathcal A\), so tau kills it.
In particular \(F(z)-\log(1+z)\) tends to gamma but has
constant tau image -1. Commuting this rule with the limit
on all such germs is impossible. Indeed
\[
 J(z)=F(z)-2F(2z)+F(4z)
     = E_1(z)-2E_1(2z)+E_1(4z)
\]
decays exponentially on the positive axis but \(\tau J=-1\).
This remains a counterexample for real limits after any
fixed number of ordinary differentiations used to check
decay, since the real derivatives decay as well.

## Independent translations from successive blocks

For distinct positive rational rates \(a_1,\ldots,a_d\),
the functions \(F(a_i z)\) are algebraically independent over
the fraction field of \(\mathcal A\). In particular one can
synchronize their translations by a derivation killing this
field. This assertion concerns functions at the origin.

Choose linear combinations \(L_i=\sum_j c_{ij}F(a_j z)\)
over the rationals with
\(\sum_j c_{ij}a_j^h=\delta_{ih}\) for \(1\le h\le d\).
They exist by Vandermonde inversion. On the ring generated
by \(\mathcal A,L_h,\ldots,L_d\), define a derivation by
the coefficient rule
\[
 [z^j]\tau_h f\equiv p^{h+1}[z^{hp+j}]f\pmod p
\]
for every fixed \(j\ge0\) and all sufficiently large p.
It kills \(\mathcal A\) and the \(L_i\) with \(i>h\), and
\[
 \tau_h L_h=-1/(h\,h!).
\]
Indeed in degrees \(n\le hp+j\) the denominator cost of
every generator is at most \(\lfloor n/p\rfloor\), except
possibly at degree hp. At \(n=kp,\ 1\le k<h\), the numerator
\(\sum_j c_{ij}a_j^{kp}\) vanishes modulo p by Fermat, so the
extra p in the denominator is absorbed. At hp the leading
residue follows from \((hp)!/p^h\equiv(-1)^h h!\).
In any product reaching \(hp+j\) the only contribution
at cost \(h+1\) uses exactly one factor at hp, the others
at total degree j. Thus the coefficient rule gives the
indicated derivation by Leibniz. It is well defined on
actual germs by uniqueness of the rational residues.

Apply \(\tau_1\) to any polynomial relation, after clearing
denominators, as many times as the highest degree in \(L_1\).
This isolates the leading coefficient. Repeating in the
successive rings isolates a nonzero element of \(\mathcal A\),
a contradiction. In particular the normalized partial
derivatives \(-h\,h!\tau_h\) extend by fixing the earlier
coordinates. Their sum with weights
\([T^h](1-\prod_i(1-T/a_i))\) maps every \(F(a_i z)\)
to one and kills the previous decaying example.

## The coefficient ring still admits exponentially accurate mimics

Put \(r_n=2^{-n}\lfloor 2^n H_n\rfloor\), with \(H_0=0\), and
\[
 A(z)=e^{-z}\sum_{n\ge0}r_n z^n/n!.
\]
This entire function belongs to \(\mathcal A\), even with
exponential growth bounds on both the normalized coefficients
and their common denominators. Yet \(0\le F(x)-A(x)\le e^{-x/2}\)
for \(x>0\) by the harmonic generating identity.
The synchronized derivation sends \(F-A\) to one.
This counterexample uses only rational rounding of harmonic
numbers. It requires no prior value of gamma.

The rounded series does not satisfy a linear differential
equation over \(\mathbb Q(z)\). Indeed otherwise
\(s_n=2^n r_n\) is polynomial-recursive by multiplying A by
\(e^z\) and converting coefficients. So are the integers
\[
 w_n=2^n-n(s_n-2s_{n-1})=O(n)
\]
by the bounded rounding error. The ordinary series of w would
be rational by the [Pólya–Carlson theorem](https://pure.mpg.de/pubman/item/item_3362941_5/component/file_3400691/MPIM-Preprint_2021-40.pdf#page=10),
since infinitely many integer coefficients are nonzero
(\(w_p\equiv2\bmod p\)) and a linear equation has only
finitely many candidate singularities.

An integer sequence with rational generating function and
linear growth is eventually affine on each residue class
modulo some positive M. Indeed the shift acts on the
finite-dimensional rational span of the tails, preserving
the lattice of integer-valued sequences there. This lattice
is finitely generated by embedding via finitely many initial
coordinates, and spans by construction. In these coordinates
the powers of the shift are \(O(n)\). Its eigenvalues are
algebraic integers with all conjugates of modulus at most one,
so are zero or roots of unity by Kronecker, and nonzero
Jordan blocks have size at most two. In particular for large
multiples of M write \(w_n=an+b\) over the rationals.
At \(n=Mp,2Mp\) reduction modulo sufficiently large primes
would give \(b\equiv2^M\equiv2^{2M}\pmod p\), impossible.

## A precision obstruction for any fixed denominator base

Let \(B\ge2\) be an integer. For any polynomial-recursive
rational sequence \(u_n\) with \(B^n u_n\) integral,
\[
 \limsup |H_n-u_n|^{1/n}>1/B .
\]
Indeed if the opposite inequality held, the integer sequence
\(w_n=B^n-n(s_n-Bs_{n-1}),\ s_n=B^n u_n\), would have
subexponential growth and satisfy \(w_p\equiv B\bmod p\).
The same natural boundary argument would force rationality.
In the lattice argument the shift now has subexponential
powers, so its eigenvalues still have modulus at most one.
The sequence is eventually polynomial on each residue class
for some M, allowing arbitrary polynomial degrees. The constant
coefficient on the class zero again reduces at \(Mp,2Mp\)
to both \(B^M\) and \(B^{2M}\) for almost all primes, impossible.
The statement is unchanged by adding a fixed rational constant
to the target (clear the fixed denominator in w).

## Exclusion when the derivative of the ordinary series is algebraic

Suppose \(u_n\in\mathbb Q\) is integral outside a fixed finite
set of primes and \(\limsup |H_n-u_n|^{1/n}<1\). Write
\(R=(1-z)\sum_{n\ge0}u_n z^n\). Then R has additive monodromy
at 1 since
\[
 R=-\log(1-z)+\text{a function analytic on a disk of radius greater than one}.
\]
Any homogeneous linear differential equation for R has 1 in
its solution space, by taking the difference around a loop.
In particular the minimal operator, if it exists, is reducible
with a right factor \(d/dz\). Moreover \(R'\) is transcendental
over \(\mathbb C(z)\).

For the last assertion suppose \(R'\) algebraic. A polynomial
relation can be taken over \(\mathbb Q\) by linear algebra on
the rational Taylor coefficients. The irreducible polynomial
is absolutely irreducible, since a geometric factor vanishing
on this rational series would have all its conjugates vanishing
there too. Outside finitely many primes its reduction stays
absolutely irreducible by specialization and is separable in
the function variable. Likewise the specified branch above 1
with residue -1 reduces to a Laurent branch at every sufficiently
large prime. To see this, expand at 1. The coefficients of the
branch are algebraic by Newton–Puiseux. Translate by an initial
Laurent polynomial and divide out a sufficiently large power
of the local parameter in the remainder. The simple-root
implicit function theorem then determines the tail recursively
over a number field with only finitely many primes inverted.
Indeed one takes the truncation beyond the valuation of the
nonzero partial derivative and far enough that all nonlinear
terms have larger order than the linear one.

On the reduced curve, the field derivation \(d/dz\) is
determined by separability. At the branch over zero the
reduced series for \(R'\) is still a formal derivative since
the coefficients of R are integral at this prime. Thus
\((d/dz)^{p-1}R'=0\) at this branch. The expansion is an
embedding of the reduced function field, hence this identity
holds in the field. At the branch over 1 the simple pole
instead gives a nonzero term of order \(-p\), a contradiction.

## Two distinctions for the real limit

Linear differential equations alone still allow a counterexample
to transfer. For every integer \(m\ge2\) the function \(F(z^m)\)
lies in \(\mathcal A\), since \(k\,k!\) divides \((mk)!\).
It also satisfies a linear differential equation over
\(\mathbb Q(z)\) by its derivative \(m(1-e^{-z^m})/z\).
The synchronized derivation therefore sends
\[
 2F(z^2)-F(z)-F(z^3)
\]
to -1. The displayed function decays exponentially on the
positive axis by cancellation of the constant and log terms.
These polynomial pullbacks have growth order greater than one,
so this example leaves open a restriction to exponential type.

There is a positive statement in the finite ring generated by
\(F(a_i z), \log(1+z), z\) over the rationals. Its exponentially
decaying ideal on the positive ray is stable under synchronized
translation. In fact replace \(F(a_i z)\) by
\(T+\gamma+\log a_i\), and \(\log(1+z)\) by \(T+\log(1+w)\),
where \(w=1/z,\ T=\log z\). Clear any negative powers of w.
Exponential decay forces every coefficient in w to vanish as a
polynomial in T, since the first nonzero one would dominate the
remainder along the ray. Now \(\log(1+w)\) is transcendental
over \(\mathbb C(w)\) by its loop translations. Thus the
replacement polynomial vanishes even with the logarithm
coordinate free. Differentiation in T with this coordinate
held fixed is precisely synchronized translation. Substituting
back introduces only exponentially small errors.

This property does not decide the candidate \(F(z)-\log(1+z)-q\).
Even at \(q=\gamma\) it decays only as \(-1/z\). To get
exponential decay one can use \(\log(z+e^{-z})\) instead.
Its germ at zero belongs to \(\mathcal A\) by the exponential
generating function product rule and formal differentiation.
For this larger ring stability would rule out rational gamma,
but the logarithm coordinate is no longer free in the above
replacement. Its difference from \(\log z\) is exponentially
small, precisely the scale discarded in the proof.

## Synchronization for arbitrary positive integral powers

Use the smaller ring \(\mathcal B\) of convergent rational
series with all coefficients integral outside a fixed finite
set of primes. For finitely many distinct pairs of positive
rational a and positive integer m, the functions \(F(az^m)\)
are jointly algebraically independent over its fraction field.
This allows a derivation sending each to one and killing
\(\mathcal B\), even in the presence of the polynomial pullbacks.

For each m separately use the previous Vandermonde change
of basis, obtaining \(L_{m,h}\) where the first nonvanishing
power sum is the h-th and is one. Associate to it the numbers
\[
 b=mh,\qquad e=h+1,\qquad w=e/b.
\]
Order these generators by decreasing w, with smaller b first
in a tie. The pair \((w,b)\) specifies both m and h. At each
stage consider only the remaining generators and the base.
For the first remaining generator, use the residue operator
\[
 [z^j]\tau f\equiv p^e[z^{bp+j}]f\pmod p .
\]
It maps that generator to \(-1/(h\,h!)\) and kills the others.

To verify Leibniz fix j and take p sufficiently large. Up
through degree \(bp+j\), a term of \(L_{m',h'}\) with degree
D has cost at most \(w D/p\). Indeed the terms of degree
\(m'kp\) cost at most k for \(k<h'\), and at most \(k+1\)
otherwise. Between such multiples the cost is bounded by
the lower block index. Equality at positive degree can only
occur at \(D=m'h'p\) for a generator tied for the top ratio.
By the tie rule the only such degree within range is bp,
for the chosen generator. More explicitly, in a product
round each positive-cost degree down to its block start
\(m'kp\). The sum of these starts is at most bp, being a
multiple of p. Equality of the total cost with e forces
equality in all these bounds. A term strictly above a block
start has cost at most k, so it cannot attain equality.
Thus one factor contributes degree bp and the rest contribute
total j, proving the rule. Repeating the independence argument
over the successive rings proves the assertion.

For the generators \(F(z^m)\) at rate one, write
\(S(P)=\sum_m \partial P/\partial F(z^m)\). On the linear
span of these functions and 1 over the rationals, preservation
of exponential decay by S is equivalent to irrationality of
gamma. Indeed a linear combination with coefficients \(a_m\)
and constant b decays exactly when
\[
 \sum m a_m=0,\qquad b+\gamma\sum a_m=0.
\]
The choice \(a_1=2,\ a_2=-1\) gives the converse if gamma
is rational. This isolates a comparison problem for a
derivation built from actual residue operators.

## Boundary failure over the larger coefficient ring

Even \(\mathcal B\) permits rapidly convergent approximations
to every real number in \([0,1]\). Put
\[
 u=z/(1+z),\qquad s=1-\prod_{k\ge1}(1-u^k).
\]
The series s has integer coefficients, zero constant term,
and analytic continuation along the positive axis. For
\(z>0\), \(0<s<1\) and \(1-s\le e^{-z}\) by
\(\log(1-u^k)\le-u^k\). For binary digits \(d_j\) of a
number c in the indicated interval, put
\[
 B_c(z)=\sum_{j\ge1} d_j(s(z)/2)^j.
\]
This lies in \(\mathcal B\) with only powers of two in the
denominators. Moreover \(0\le c-B_c(z)\le2e^{-z}\).
Hence \(2F(z)-F(z^2)-B_\gamma(z)\) decays exponentially
and its synchronized image is one. This construction uses
the digits of the target and does not yield a rational
constant or a differential equation for \(B_\gamma\).

[Coefficient checks](gamma_transfer_derivation.py) cover
378 first and higher block identities and 312 identities
for mixed powers.

## Exact decay ideal with regular singular coefficients

Restrict the coefficient ring to functions in \(\mathcal B\)
continuable along the positive axis and satisfying linear
differential equations regular singular at infinity. Denote
this ring by \(\mathcal C\). Closure under sums and products
follows by direct sums and tensor products. Write \(Y_i=F(a_i
z^{m_i})\), and put \(c_i=\gamma+\log a_i\).

The ideal in \(\mathcal C[Y_1,\ldots,Y_s]\) of elements
decaying as \(O(e^{-\epsilon x})\) for some positive epsilon
on the positive axis is exactly the extension of
\[
 I=\ker\big(\mathbb Q[T_1,\ldots,T_s]\longrightarrow
 \mathbb C[t],\quad T_i\mapsto m_i t+c_i\big).
\]
Indeed after replacing \(Y_i\) by \(m_i\log z+c_i\) the error
is exponentially small because each coefficient has at most
polynomial growth and all discarded terms are exponential
integrals at positive rates. The replaced expression has a
convergent regular singular expansion at infinity. If it
decays exponentially it vanishes identically. For detail,
take the largest real exponent and highest log power among
its leading nonvanishing terms. After division by this
power of x and log x one gets a finite sum of exponentials
in \(\log x\) with distinct real frequencies, plus \(o(1)\).
Such a sum cannot tend to zero unless all coefficients vanish,
by the mean square over long intervals in \(\log x\).

Continue the zero identity back to the punctured disk at
zero. The coefficients are single valued there, while the
logarithm admits all translates by \(2\pi i\mathbb Z\).
Consequently the identity holds with an independent variable
t replacing \(\log z\). Choose a rational basis of the
finite span of the coefficient germs. It is also complex
linearly independent, since a finite Taylor minor has full
rank over the rationals. Collecting this basis puts each
polynomial multiplier in I. The converse follows by the
same asymptotic substitution.

In particular at rates one with at least two distinct powers
m the linear decay ideal is stable under synchronized
translation exactly when gamma is irrational, and the full
ideal is stable exactly when gamma is transcendental. Indeed
two coordinates recover t and gamma by rational linear
combinations. Simultaneous translation fixes t and translates
gamma. For algebraic gamma its minimal polynomial is
separable and its derivative does not vanish at gamma.
For transcendental gamma the only relations are those already
valid in independent variables t and gamma. Thus adjoining
the indicated regular singular coefficients gives no extra
constraint on the unresolved scalar comparison.
