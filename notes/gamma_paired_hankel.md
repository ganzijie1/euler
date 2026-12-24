# Integer moment matrices with opposite Euler constants

Use the derivative of the [quadratic pullback](euler-mascheroni-exponential-period.md#a-fixed-quadratic-pullback-and-its-sampled-generating-function).
With \(y=t^2\), define
\[
 d\mu_+=(e^{-y}+(y-1)e^{-t})\,dy/y,\qquad
 d\mu_-=((1+2t)e^{-t}-e^{-y})\,dy/y.
\]
Both are positive. For the first use \(e^{t-t^2}>1-t^2\).
For the second, \(\log(1+t)\ge t-t^2/2\).
The integral of \((e^{-y}-e^{-t})dy/y\) equals \(\gamma\)
by integrating the pullback derivative. Thus the masses are
\(2+\gamma,4-\gamma\). For \(k\ge1\) put
\(a_k=(k-1)!-2(2k-1)!\). The moments of \(y^k\) are integers
\[
 m_k^+=a_k+2(2k+1)!,\qquad m_k^-=-a_k+4(2k)!.
\]

For either sign take \(H=(m_{i+j})_{1\le i,j\le n}\),
\(b=(m_i)_{1\le i\le n}\), and \(R=b^tH^{-1}b\).
Strict positivity gives invertibility and completing the square gives
\[
 \min_{\deg P\le n,\ P(0)=1}\int P(y)^2\,d\mu=m_0-R .
\]
Consequently \(R_+-2<\gamma<4-R_-\). The two errors are
each of exact order \(1/\log(n+2)\).

## Proof of the rate

After the change to t each density is continuous and positive
at zero with limit 2. At infinity they are asymptotic to
\(2t e^{-t}\) and \(4e^{-t}\), respectively. By compactness
each density lies between positive constant multiples of
\(\operatorname{sech}(2t)\) and \(\operatorname{sech}(t/2)\).
Rescaling and even reflection reduce both comparisons to the
minimum for even polynomials in x of degree at most \(2n\)
with value 1 at zero and weight \(dx/\cosh(\pi x)\) on the line.

For completeness, expand
\[
 G(x,z)=\frac{\exp(2x\arctan z)}{\sqrt{1+z^2}}
 =\sum_{k\ge0}p_k(x)z^k .
\]
The substitution \(u=e^{2\pi x}\) and the beta integral give
\(\int e^{2ax}dx/\cosh(\pi x)=1/\cos a\) for \(|a|<\pi/2\).
Hence the integral of \(G(x,z)G(x,w)\) with this weight equals
\(1/(1-zw)\) near zero. Exponential domination allows coefficient
extraction. Thus the polynomials are orthonormal, of degree k
and parity k. Cauchy-Schwarz with equality for the evaluation
kernel gives the minimum
\[
 \left(\sum_{j=0}^n p_{2j}(0)^2\right)^{-1}
 =\left(\sum_{j=0}^n \binom{2j}{j}^2/16^j\right)^{-1}
 \sim\pi/\log n .
\]
This proves the two-sided rate for the original minima.

The [exact computation](gamma_paired_hankel.py) at n equal to
32 gives reduced denominator bit lengths 6897 and 6751. The
error bounds imply that a vanishing product of a reduced
denominator and its error would require a subsequence of
denominators \(o(\log n)\). The numerical data alone do not
rule out a subsequence.

## Cancelling the odd Gaussian moments

For the next construction replace \(y-1\) in the first measure
by \(t-1\). With respect to dt the new pair is
\[
 2 e^{-t}(1+h(t)),\quad 2 e^{-t}(2-h(t)),\qquad
 h(t)=\frac{e^{t-t^2}-1}{t}.
\]
Both are comparable to \(e^{-t}\). Indeed \(h(0)=1\) by
continuity, \(h(\infty)=0\), and \(-1<h(t)<1\) for \(t>0\).
The lower inequality follows by separating at 1 and the upper
one from \(\log(1+t)>t-t^2\).

Take any rational polynomial \(W=\sum w_k t^k\) nonnegative
on the half-line with \(w_0=1\). Impose the one rational condition
\[
 \sum_{j\ge0}g_j w_{2j+1}=0,\qquad g_j=(2j)!/(4^j j!).
\]
This cancels the coefficient of \(\sqrt\pi\) on integrating
the odd terms against \(2e^{-t^2}dt/t\). Put
\[
 I=\sum_{k\ge0} k!w_k,\qquad
 B=\sum_{j\ge1}(j-1)!w_{2j}-2\sum_{k\ge1}(k-1)!w_k .
\]
The integrals of W against the pair are precisely
\(\gamma+B+2I\) and \(4I-B-\gamma\). Thus
\[
 -B-2I<\gamma<4I-B.
\]
Both errors are comparable to I uniformly in W.

Let \(P=\sum_{k=0}^n(-1)^k\binom nk t^k/(k+1)!\),
\(S=P^2\), \(s_j=[t^j]S\). For \(n\ge1\) take
\[
 c=-\frac{\sum_j g_j s_{2j+1}}{\sum_j g_j s_{2j}},\qquad
 W=(1+ct)S.
\]
The signs show \(c>0\). Write \(S(t)=A(t)-D(t)\) for its even
part minus the absolute odd part. Then \(D(t)\le A(t)\) on the
half-line and c is the ratio of the Gaussian integrals on that
half-line of \(D(t)/t\) and \(A(t)\). On \([0,1]\),
\(D(t)/t\le D(1)\le A(1)\). On \([1,\infty)\) the integrand
before weighting is bounded by A. The denominator is at least
\(e^{-4}A(1)\) by restriction to \([1,2]\). Hence \(c<56\).

The ordinary Laguerre polynomials \(L_j\) have unit norm for
\(e^{-t}dt\) and value 1 at zero. The binomial sum gives
\((n+1)P=\sum_{j=0}^n L_j=L_n^{(1)}\), whose squared norm
for \(te^{-t}dt\) is \(n+1\). These orthogonality identities
follow by integrating the Rodrigues formula
\(t^\alpha e^{-t} L_j^{(\alpha)}
=(d/dt)^j(e^{-t}t^{j+\alpha})/j!\) by parts j times.
It follows that \(I=(1+c)/(n+1)\).

Conversely every feasible W of degree at most \(2n+1\)
satisfies \(I\ge1/(n+1)\). Factor the nonnegative polynomial
\(W(x^2)\) as the modulus square of a polynomial of degree at
most \(2n+1\) by pairing conjugate roots and halving real
multiplicities. Averaging over the two signs gives
\(W(t)=|U(t)|^2+t|V(t)|^2\) with \(\deg U\le n\),
\(|U(0)|=1\). Expanding U in the ordinary Laguerre basis
and using Cauchy-Schwarz proves the inequality.

In particular a common denominator Q for the two rational
endpoints satisfies \(6QI\ge1\) by their distinctness. Hence
neither error times Q can tend to zero, even along a subsequence.
The individual reduced denominators need separate analysis.
For n equal to 256 the two endpoints are approximately
0.56063606 and 0.58792678, both with 4373-bit reduced denominators.

## A growing order of contact

Let \(s\ge1\) be integral, \(m=2s^2\), and now take
\[
 P=\frac{L_n^{(m)}}{\binom{n+m}m}
   =\sum_{k=0}^n\frac{(-1)^k\binom nk}{k!\binom{m+k}k}t^k.
\]
Construct c, W and B as above. The same sign argument gives
\(0<c<56\). Put \(I_j=\int_0^\infty t^{j-1}W(t)e^{-t}dt\)
for positive j, exactly computable as a factorial sum. Then
\[
 I_m=\frac{(m-1)!(1+mc)}{\binom{n+m}m}.
\]
Indeed \(L_n^{(m)}=\sum_{k=0}^n L_k^{(m-1)}\) by the
binomial sum. The squared norm under \(t^{m-1}e^{-t}\) is
\((m-1)!\binom{n+m}m\) by orthogonality. Under \(t^m e^{-t}\)
it is \(m!\binom{n+m}m\).

For \(f(t)=e^{t-t^2}=\sum d_jt^j\) we have
\(d_0=d_1=1,\ jd_j=d_{j-1}-2d_{j-2}\) for \(j\ge2\).
The identity from the Gaussian cancellation is
\[
 \gamma+B=2\int_0^\infty W(t)e^{-t}(f(t)-1)\,dt/t.
\]
For every real u, the circle of radius s about u has
\(|f(z)|\le\exp(1/4+s^2)<2\cdot3^{s^2}\) by completing
the square in the real part. Cauchy's derivative formula
and the real Taylor remainder yield the rational enclosure
\[
 C=-B+2\sum_{j=1}^{m-1} d_j I_j,\qquad
 |\gamma-C|<R=\frac{4\cdot3^{s^2}}{s^m} I_m .
\]
Taking \(n=4s^3\), Stirling's formula gives
\[
 \log R=(\tfrac12\log 3-2)m+O(s+\log m).
\]
Here \(\log\binom{n+m}m=m\log n-\log(m!)+O(m^2/n)\)
and \(m^2=ns\). Thus this construction achieves a certified
stretched exponential error. At \(s=4,n=256\) the radius
is below \(2\cdot10^{-19}\), while the reduced denominator of
C has 4635 bits. The rigorous error interval from direct Arb
comparison is between \(3.02\cdot10^{-22}\) and
\(3.04\cdot10^{-22}\). No nonvanishing assertion for all n
is implicit in the symmetric enclosure.

## Exact prime powers in the center

Let p be a prime with \(p>m,\ p^2>2n+m+2\) and
\(h=\lfloor n/p\rfloor=\lfloor(n+m)/p\rfloor\ge1\).
If \(c\) is p-integral then
\[
 p^{h+1}C\equiv\frac{(-1)^{h+1}}{h\,h!}\pmod p .
\]
In particular the reduced denominator exponent is exactly \(h+1\).

Indeed the coefficient of degree k of P has valuation at least
\(-\lfloor k/p\rfloor\). In the formula
\((-1)^k\binom nk m!/(m+k)!\), a carry from adding m to the
residue of k implies that this residue exceeds \(n\bmod p\),
so the binomial coefficient compensates the extra factor of p.
At \(k=hp\) the binomial coefficient is 1 modulo p and
\(p^h [t^{hp}]P\equiv1/h!\) by Wilson's theorem.
Thus \(v_p(w_k)\ge-\lfloor k/p\rfloor\). The exponential
moments \(I_j\) are p-integral, as are the \(d_j\) used.
The terms with \((k-1)!\) in B have valuation at least -1.
For the Gaussian term at \(k=2j\), the valuation is at least
\[
 \lfloor(j-1)/p\rfloor-\lfloor 2j/p\rfloor.
\]
This is at least \(-h\) except at \(j=hp\), since \(j\le n\).
At that index only the product of the two degree hp terms
can survive in \(p^{2h}w_{2hp}\). The result follows from
\((hp-1)!/p^{h-1}\equiv(-1)^h(h-1)!\pmod p\) and the minus
sign of the Gaussian contribution to C.

The script checks 64 eligible pairs across five parameter
choices, including 32 at \(n=256,m=32\). No c had a pole at
these primes. This observation is finite. Unconditionally
the common denominator of c and C is divisible by every prime
in \(((n+m)/2,n]\) for large \(n=4s^3\), whether c has a pole
or not. Its logarithm is therefore at least \((1/2-o(1))n\).
The radius R times that common denominator diverges. This
comparison does not bound the actual error from below or
settle the reduced denominator of C alone at poles of c.

## A dyadic correction and an unconditional denominator bound

Set \(A=\sum_jg_js_{2j}\) using the coefficients of \(P^2\).
Take a power of two \(D\ge A m\binom{n+m}m\), and put
\[
 b=\lfloor Dc\rfloor/D,\quad u=(c-b)A,\qquad
 \widetilde W=(1+bt)P^2+ut .
\]
Then \(0\le u\le1/(m\binom{n+m}m)\). The linear correction
restores the odd Gaussian condition exactly since \(g_0=1\).
The new mass is
\((m-1)!(1+mb)/\binom{n+m}m+u m!\), giving the same
asymptotic for the log radius. Define \(\widetilde C\) by the
same center formula using the new weight.

For every prime in the exact prime powers calculation, b is
p-integral. Before adding \(ut\) the residue calculation thus
applies, since it only uses p-integrality. Also u is minus
the odd Gaussian functional on \((1+bt)P^2\). At each index
\(2j+1\) the valuation of its summand is at least
\[
 -\min(2h,\lfloor(2j+1)/p\rfloor)+\lfloor 2j/p\rfloor-\lfloor j/p\rfloor
 \ge -h .
\]
The cap \(2h\) follows from the bound on each factor P.
For \(j<hp\) the two floors involving \(2j\) and \(2j+1\)
differ by at most one. For \(hp\le j\le n\), use the cap
and \(\lfloor 2j/p\rfloor\ge2h\).
Consequently the added term changes the center only by a
number of valuation at least \(-h\). Therefore
\[
 v_p(\widetilde C)=-h-1
\]
without a condition on the denominator of c.

For \(n=4s^3,\ m=2s^2\) this implies
\[
 \log\operatorname{den}(\widetilde C)
 \ge (1/3-o(1))n\log n .
\]
Indeed fix \(0<\epsilon<1/3\) and consider
\(n^{2/3+\epsilon}<p\le n\). Before exclusions the sum of
\((h+1)\log p\) is at least \(n\sum_p(\log p)/p\), giving
\((1/3-\epsilon+o(1))n\log n\) by partial summation.
An excluded prime has \(n<kp\le n+m\) for some
\(k\le2n^{1/3-\epsilon}\), and \(h+1\le k\). Their total
cost is bounded by
\(\log n\sum_k k(m/k+1)=o(n\log n)\).
Letting \(\epsilon\) decrease proves the result.

At \(n=256,m=32\) the correction with the least such D
reduces the denominator bit length to 2914 with radius below
\(2.04\cdot10^{-19}\). The script checks the repaired residues
on all 64 eligible pairs as well.

## Two scales give geometric convergence

Replace the Gaussian by \(e^{-t^2/L}\) for a positive integer L.
The constant becomes \(\gamma+\log L\), since the difference
of Gaussian integrals with measure \(2dt/t\) is \(\log L\).
Replace \(g_j\) by \(L^jg_j\) in the odd condition, as the
common factor \(\sqrt{\pi L}\) comes out. Replace the Gaussian
summand in B at index j by \(L^j(j-1)!w_{2j}\).
Construct the dyadic weight separately for each L. The bound
on c persists since the comparison on \([1,2]\) still applies.
Write \(C_L\) for the repaired center with these changes and
\(d_j=[z^j]e^{z-z^2/L}\). For real u the maximum of the
modulus of this last function on the circle of radius \(\rho\)
about u is at most \(\exp(L/4+\rho^2/L)\). Hence
\[
 |\gamma+\log L-C_L|< 2 I_m \rho^{-m}\exp(L/4+\rho^2/L).
\]
Let \(n=m=2^k\), \(k\ge2\). Take \(L=n,2n\) and
\(\rho=L/2\), replacing the exponential by \(3^{L/2}\)
for rational bounds \(R_L\). The rational number
\[
 T_k=(k+1)C_n-kC_{2n}
\]
has error bounded by \(R_k^*=(k+1)R_n+kR_{2n}\).
Stirling's formula gives
\[
 \log R_k^*=-\left(1+\log 2-\tfrac12\log 3\right)n+O(\log n).
\]
The first scale dominates since the second has exponential
rate \(1+\log 4-\log 3\).

For primes \(p^2>3n+2\), \(h=\lfloor n/p\rfloor\ge1\)
and \(\lfloor 2n/p\rfloor=2h\), one has
\[
 p^{h+1}T_k\equiv
 (-1)^{h+1}(h-1)!\left(\frac{h!}{(2h)!}\right)^2
 n^h(k+1-k2^h)\pmod p .
\]
Here the earlier coefficient argument applies to P since
\(2(n\bmod p)<p\). At degree hp the normalized coefficient
is now \(h!/(2h)!\) by splitting \(n!/(n+hp)!\) into
blocks. The odd correction still has valuation at least
\(-h\), since the added powers of L are integral.
For the Taylor terms, \(j!d_j\) is p-integral by expansion
at the two scales, both p-units. Before adding the correction,
\(a!w_a\) is p-integral. Thus the terms involving
\((a+j-1)!w_a d_j\) have valuation at least -1 by writing
the factorial quotient as \(\binom{a+j}j/(a+j)\).
The correction contributes \(u j!d_j\) with valuation at
least \(-h\). The only surviving Gaussian term at depth
\(h+1\) gains the factor \(L^h\), proving the formula.

Consequently
\[
 \lim_{k\to\infty} \log\operatorname{den}(T_k)/n=+\infty .
\]
Indeed for each fixed h use primes \(n/(h+1/2)<p\le n/h\).
The nonzero integer \(k+1-k2^h\) is eventually smaller in
absolute value than every such prime. By the prime number
theorem the contribution to the lower limit is at least
\((h+1)(1/h-1/(h+1/2))\). Summing any finite number of
these disjoint bands proves the claim by harmonic divergence.
Thus the certified radius times the reduced denominator grows
without bound. Much smaller actual errors remain logically possible.

For \(k=8\) the script gives \(R_k^*<1.554\cdot10^{-125}\),
actual absolute error between \(1.7208\cdot10^{-157}\) and
\(1.7210\cdot10^{-157}\), and a 4431-bit denominator.
It verifies the displayed congruence for 57 pairs with
\(3\le k\le8\).

## Simultaneous cancellation in the first H bands

Fix H and put \(x_i=n+2i\) for \(0\le i\le H\). Solve
\[
 \sum a_i=-k,\qquad \sum a_i x_i^j=-n^j/(2^j-1)
 \quad(1\le j\le H)
\]
by Vandermonde inversion. Then
\[
 T_{k,H}=C_n+\sum_i a_i(C_{2x_i}-C_{x_i})
\]
has the same exponential error rate as an upper bound. Indeed
the log terms cancel exactly and the coefficients grow at most
polynomially in n for fixed H by the constant determinant.
The changes to the scale lengths are bounded, so the same
Stirling estimate applies to each radius. In the leading
residue formula replace the factor \(n^h(k+1-k2^h)\) by
\[
 M_h=n^h+(2^h-1)\sum_i a_i x_i^h.
\]
This is valid away from primes dividing the scale lengths or
the weight denominators. It kills the highest power for
\(1\le h\le H\). The [scale calculation](gamma_scale_filter.py)
at \(H=3\), \(n=32,64,128\) verifies 25 cases in which the
denominator exponent fell by exactly one.

For every fixed \(h>H\) the number \(M_h\) is eventually
nonzero. Interpolate \(X^h\) at the nodes by a polynomial of
degree at most H. Its constant term is nonzero by Rolle's
theorem applied to the interpolation error at 0 and the
positive nodes, since the derivative of order \(H+1\) is
strictly positive on the open interval. The term multiplying
k in \(M_h\) is therefore a nonzero polynomial in n, with
the remaining expression also polynomial in n over the rationals.
At \(n=2^k\) their combination is eventually nonzero by
comparing the leading degrees. The primes lost to its numerator,
denominator or the scale factors have total log weight
\(O_{H,h}(\log n)\). Thus the divergent band argument still
gives \(\log\operatorname{den}(T_{k,H})/n\to\infty\).

## Growing numbers of cancellations

For fixed \(0\le a<b<13/43\) with \(a+b<1/2\), take any
\(0\le H\le n^a\). Then
\[
 \log\operatorname{den}(T_{k,H})
 \ge ((b-a)/2-o(1))n\log n.
\]
In particular any exponent \(a<1/4\) is possible. The triangle
inequality still gives an exponentially small radius, since
Lagrange interpolation bounds \(\log(1+\sum|a_i|)\) by
\(O((H+1)\log n)\), and all scales move by \(O(H)\).

To prove uniform nonvanishing set \(R(X)=X^h-Q(X)\) with Q
the preceding interpolant and \(h>H\). For \(0\le x\le n/2\),
\[
 0\le R(x)/R(0)\le 1.
\]
Indeed R is the product of \(\prod_i(X-x_i)\) and the complete
homogeneous symmetric polynomial of degree \(h-H-1\) in
\(X,x_0,\ldots,x_H\), by polynomial division (expand the
reciprocal of the product at infinity). In the quotient by
its value at zero the latter factor is at most
\(\sum_{j\ge0}(x/n)^j\), by multiplying monomials in the
nodes by \(x_0^j=n^j\). The product contributes at most
\(1-x/n\). Expanding \(1/(2^j-1)\) geometrically now gives
\[
 M_h/(2^h-1)=-kR(0)+
 \sum_{\ell\ge1}(R(n/2^\ell)-R(0)).
\]
The series converges and its terms have the same weak sign
as the nonzero initial term.

The integer \(2^H H!\prod_{j=1}^H(2^j-1)\) clears all the
weights by the Lagrange formula on the equally spaced nodes.
Its log is \(O((H+1)^2)\). After clearing, the numerator of
\(M_h\) has log size \(O((H+1)^2+h\log n)\), also covering the
cost of discarding primes in the scales and denominators.
Summing those costs times \(h+1\) for \(H<h\le n^b\) gives
\(O(n^{2b+2a}+n^{3b}\log n)=o(n)\).

The prime log weight in each band is asymptotic to its length
uniformly by the [Guth–Maynard short interval theorem](https://arxiv.org/abs/2405.20552).
Indeed the length is comparable to \(n/h^2\), exceeding
\((n/h)^{17/30+\epsilon}\) for some fixed positive epsilon
by the restriction on b. Summing lengths times \(h+1\)
gives the claimed bound by the harmonic sum.

## A single prime for the odd rounding variant

Let \(k\ge4,\ n=m=2^k,\ L=2^\ell\) for \(\ell=k,k+1\).
In the dyadic correction take D twice the smallest permitted
power of two, and round \(Dc\) down to an odd integer. This
preserves the bound on u and gives \(v_2(b)=-d\) for \(D=2^d\).
Indeed \(Ac\ge -s_1=2n/(n+1)\) by the signs, so the numerator
is positive. Also \(d>2k+4\) by the central binomial bound.
The resulting center satisfies
\[
 -v_2(C_L)=d+(\ell-1)(n/2-1)-k .
\]

Write \(S_a=a![t^a]P^2\). The corresponding coefficients of P are
\((-1)^i\binom{2n}{n-i}/\binom{2n}n\), of valuations
\(k-v_2(i)\) for \(0<i<n\), zero at 0 and -1 at n.
Consequently \(v_2(S_{2n})=-1\), all earlier coefficients
are integral at 2, and the odd indices have valuation at least k.
Indeed distinct factors pair with a factor two, and for odd a
one factor has odd index. The Gaussian functional A is integral
at 2 by summing \(S_{2j}L^j/(4^j j!)\). Likewise its odd analogue
on the square is integral, using \(S_{2j+1}/(2j+1)\) in that
sum, so \(v_2(u)\ge-d\).

Write \(J_j=I_j/j!\). The contribution of \(btP^2+ut\) is
\(b\sum_a S_a\binom{j+a}a+u\). The remaining part has
valuation at least \(-1-\lfloor\log_2(3n)\rfloor\), since the
summands are \(S_a\binom{j+a}a/(j+a)\). For even
\(2\le q\le n-2\) define \(E_q=\sum_{j=q}^{n-1}\binom jq J_j\).
The coefficient multiplying \(bS_a\) is
\[
 \binom{a+q}a\binom{n+a}{a+q+1}
 =\frac{n}{a+q+1}\binom{n+a}a\binom{n-1}q.
\]
For even a its valuation is at least k since the denominator
is odd. At \(a=2n\) both binomial factors are odd, giving
equality. For odd a, \(a+q+1<4n\).
If it equals \(2n\) then \(n<a<2n\), so the first binomial
on the right is even by the binary carry. Thus every term
including \(S_a\) has valuation at least k except the unique
term \(a=2n\) of valuation \(k-1\). The u coefficient is
\(\binom n{q+1}\) of valuation k. Hence
\(v_2(E_q)=k-1-d\).

Expanding the Taylor sum by powers of \(-1/L\), its terms
of positive index r are
\(2(-1/L)^r(2r)!E_{2r}/r!\), of valuation
\(k-d-(\ell-1)r\). The last term has strictly smallest
valuation. The constant index and B have valuation at least
\(-d-1-\lfloor\log_2(3n)\rfloor\) by the factorial formulas
(for the Gaussian part use \(v_2((2j)!)\le 2j\)).
This proves the equality. Since A increases with L, the second
scale has \(d_{2n}\ge d_n\), so in the paired expression its
term dominates even after multiplication by k. The exponent
in the denominator of the pair is exactly
\[
 d_{2n}+k(n/2-1)-k-v_2(k).
\]

## Cost of exact power cancellations on a compact scale interval

Let real weights on \(n\le L\le 2n\) sum to one. Suppose they
kill all powers from 1 to H and from -1 to -H. Put
\(z=L/(\sqrt2 n)\) and \(\eta=3/\sqrt2-2\). The Laurent
polynomial \((z+z^{-1}-2)^H\) has constant coefficient
\((-1)^H\binom{2H}H\) and absolute value at most \(\eta^H\).
Consequently
\[
 \sum_L|w_L|\ge\binom{2H}H/\eta^H .
\]
The optimized circle majorant for a single scale with \(m=n\)
is \(2 I_n\exp(L/4+n/2)(nL/2)^{-n/2}\).
The factor after \(2I_n\) decreases until \(L=2n\), and
\(I_n\ge (n-1)!/\binom{2n}n\). Thus every such majorant is
at least \(\exp(-n\log 4-O(\log n))\).
For \(H=n/2-1\) the sum of the absolute weighted majorants
grows exponentially, since \(\tfrac12\log(4/\eta)>\log 4\).
Even killing only the first n positive powers incurs this
problem. Apply the weights to the Chebyshev polynomial
\(T_n(3-2L/n)\), which is bounded by one on the scale interval
but takes value at least \((3+\sqrt8)^n/2\) at zero.
This obstruction concerns separate majorants. A direct estimate
of the signed remainder can retain cancellations lost here.

## The actual signed remainder after complete cancellation

Take a common weight \(W=P^2\), with no scale-specific correction.
Suppose a signed sum of scales has mass one, kills \(\log L\),
all powers \(L^{a/2}\) for \(1\le a\le 2n\) and all \(L^{-r}\)
for \(1\le r\le\lfloor(m-1)/2\rfloor\). Such real weights exist
on a sufficiently large set of nodes in any interval of positive
length in the positive axis by linear independence of these
functions and 1 (put \(L=e^x\)). The resulting center after
summing the Taylor expressions is rational regardless of the
weights. The positive powers remove all nonconstant Gaussian
moments including the odd ones. The negative powers leave just
the degree \(m-1\) truncation of \(e^t\). Writing \(w_a=[t^a]W\),
the resulting center Z satisfies
\[
 Z/2=H_{m-1}+\sum_{a=1}^{2n} w_a (m)_a/a,
\]
where \((m)_a=m(m+1)\cdots(m+a-1)\). Indeed the coefficient
of \(w_a\) is \(\sum_{j=0}^{m-1}(a+j-1)!/j!\).

In fact
\[
 0\le Z/2-H_{m-1}+H_{2n}\le 2/m .
\]
Let X have density \(t^{m-1}e^{-t}/(m-1)!\) and let
\(P_i=L_i^{(m)}/B_i,\ B_i=\binom{m+i}i\). The sum in the
formula for Z is \(\int_0^1(\mathbb E P_n(zX)^2-1)dz/z\).
By expanding the coefficients and taking factorial moments
of a binomial random variable I with parameters \(n,z\),
\(P_n(zX)=\mathbb E_I P_I(X)\). Laguerre orthogonality at
parameter \(m-1\) gives
\(\mathbb E_X P_i(X)P_j(X)=1/B_{\max(i,j)}\).
For independent copies I and J the term \(I=J=0\) therefore
gives \((1-z)^{2n}\). The remaining terms are nonnegative
and bounded by \(2\mathbb E[1_{I>0}/B_I]\). Integrating gives
the upper bound \(2\sum_{i=1}^n1/(iB_i)\le 2/m\), by summing
the beta integrals \(\int_0^1 t^{i-1}(1-t)^m dt\).
The subtracted 1 together with the zero-index term gives
\(-H_{2n}\), proving the assertion.

Thus for \(m=n\), Z tends to \(-2\log2\), so even the actual
signed error stays away from zero. More generally for
\(m/n\to\lambda>0\) the limit is \(2\log(\lambda/2)\).
Convergence to gamma would force \(\lambda=2e^{\gamma/2}\).

### A spacing condition on any exceptional orders

For m comparable to n the first two nonzero corrections give
\[
 Z/2=\log\frac{4m+3}{8n+2}+
 \frac{13}{96m^2}+\frac1{8mn}-\frac1{96n^2}+O(n^{-3}).
\]
Indeed for \(\max(I,J)=1\) the integrated probability with
measure \(dz/z\) is \(1+n/(2(2n-1))\). For maximum 2 it is
\(19/32+O(1/n)\), by adding the five ordered pairs. In
general the term at i,j with positive sum is
\(\binom ni\binom nj(i+j-1)!(2n-i-j)!/(2n)!\).
The contribution from maxima at least 3 is bounded by
\(2\sum_{i\ge3}1/(iB_i)=O(m^{-3})\). Insert \(B_1,B_2\)
and the harmonic number expansions to obtain the formula.

Call an integer pair good if \(|Z-\gamma|\le n^{-3}\).
As \(n\to\infty\) along good pairs, m must tend to infinity
by the harmonic bound and \(m/n\to\theta=2e^{\gamma/2}\).
Putting \(p=4m+3,q=4n+1\) gives
\[
 p=\theta q-A/q+O(q^{-2}),\qquad
 A=(13/\theta+12-\theta)/6 .
\]
Here \(2.36<A<2.38\) from the elementary bounds
\(2.66<\theta<2.68\) (or interval evaluation).
There is at most one m for each large n. For two good pairs
with \(q_1<q_2\) and bounded ratio \(r=q_2/q_1\),
\[
 D_{12}=p_2 q_1-p_1 q_2=A(r-1/r)+O(1/q_1)
\]
is a multiple of 4. It cannot vanish along an infinite sequence.
Otherwise \(q_2-q_1=O(1)\), so on a subsequence both the
numerator and denominator differences are fixed. Collinearity
would make \(p_i/q_i\) a fixed rational number, contradicting
the nonzero correction to its limit. Hence eventually no two
good pairs lie in the same interval \(N\le n\le2N\).

There is a further conditional strengthening. If infinitely
many triples have distinct increasing n and bounded ratio
\(n_3/n_1\), then gamma is transcendental. Indeed pass to
a subsequence with fixed positive determinants \(x=D_{12}\),
\(y=D_{23}\), \(z=D_{13}\) and limiting ratios. The identity
for \(\sinh(u+v)\) applied to the logarithms of the ratios gives
\[
 (z^2-x^2-y^2)^2=4x^2y^2+x^2y^2 z^2/A^2 .
\]
Thus \(A^2\) and hence \(\theta\) are algebraic, and the
Hermite–Lindemann theorem gives the assertion. The next order
actually rules out this premise at higher precision.

### No bounded triples at error \(o(n^{-3})\)

The integrated probabilities for maxima 1, 2 and 3, respectively,
are
\[
 5/4+1/(8n)+1/(16n^2)+O(n^{-3}),\quad
 19/32+3/(32n)+O(n^{-2}),\quad 37/96+O(n^{-1}).
\]
These follow from the same factorial formula. Maxima at least
4 contribute \(O(m^{-4})\) after weighting. In terms of
\(t=p/q\), expanding the harmonic sums and the three terms gives
\[
 Z/2=\log(t/2)+\frac{13/t^2+12/t-1}{6q^2}
 +\frac{6/t+10/t^2+4/t^3}{q^3}+O(q^{-4}).
\]
Thus at error \(o(n^{-3})\),
\[
 p=\theta q-A/q-B/q^2+o(q^{-2}),\qquad
 B=6+10/\theta+4/\theta^2>0.
\]
If three such orders occur infinitely often with bounded ratios,
fix their determinants on a subsequence as before. Each ratio
\(q_j/q_i\) has a limit r determined by \(D_{ij}=A(r-1/r)\)
and \(r>1\). Its expansion from the determinant is
\[
 q_j/q_i=r-\frac{B}{Aq_i}g(r)+o(q_i^{-1}),\qquad
 g(r)=\frac{r^3-1}{r^2+1}.
\]
Multiplying consecutive ratios with limits r and s forces
\(g(rs)=s g(r)+g(s)\). But their difference equals
\[
 \frac{-s(r-1)(s-1)(rs-1)
 (r^2s^2+r^2s+r^2+rs+r+1)}
 {(r^2+1)(s^2+1)(r^2s^2+1)}<0 .
\]
This rules out such triples. For example the orders with error
at most \(n^{-4}\) have counting function \(o(\log N)\) up
to N by partition into intervals of arbitrary fixed geometric ratio.

### A conditional power gap

If gamma is rational, then for each \(\delta<1/20\), every
triple of good pairs with \(q_1<q_2<q_3\) and sufficiently large
\(q_1\) satisfies \(q_3/q_1>q_1^\delta\). In particular there
are \(O(\log\log N)\) good pairs up to N.

Here is a direct measure sufficient for this claim. For fixed
positive rational \(r=a/b\), fixed integer \(d\ge1\), and a
nonzero integer polynomial P of degree at most d and height H,
\[
 |P(e^r)|\gg_{r,d,\epsilon} H^{-d-\epsilon}.
\]
For \(0\le j\le d\) form
\[
 f_j(t)=\frac{\prod_{i=0}^d(bt-ia)^m}{(bt-ja)(m-1)!},
 \qquad F_j=\sum_{\ell\ge0} f_j^{(\ell)} .
\]
The values \(F_j(ir)\) are integers by translation and the
vanishing of derivatives below order \(m-1\). Their matrix
is invertible. A linear combination F vanishing at every node
has multiplicity at least m at each by \(F-F'=f\), where f
is the corresponding combination of the \(f_j\). Degree then
forces F and f to be zero, and the distinct simple fractions
prove independence. The sizes of the entries are bounded by
\(C^m ((d+1)m)!/(m-1)!\) by expansion, and
\[
 |e^{ir}F_j(0)-F_j(ir)|\le C^m/(m-1)!
\]
by integrating the differential equation (i is an integer
index). Take the first sufficiently large m with
\((d+1)HC^m/(m-1)!<1/2\). Some row paired with the coefficient
vector is a nonzero integer, so \(|P(e^r) F_j(0)|>1/2\)
for that row. Since \(m\log m=(1+o(1))\log H\) as H grows,
this proves the measure, including nonvanishing at bounded H.

Now put \(R=q_3/q_1\), and take x,y,z to be the three
determinants. They are positive for large \(q_1\) by the
spacing bound. Each differs from its expression \(A(r-1/r)\)
by \(O(r/q_1)\) for its own ratio r. In particular
\(xy=O(R)\) and \(x,y,z=O(R)\). Set
\[
 U=(z^2-x^2-y^2)^2-4x^2y^2,\qquad V=x^2 y^2 z^2 .
\]
Both are integers of size \(O(R^4)\) and the exact hyperbolic
identity for the approximating expressions gives
\(|UA^2-V|=O(R^4/q_1)\) by expansion. Consequently the polynomial
\[
 U(13+12X-X^2)^2-36VX^2
\]
has that same upper bound in absolute value at \(\theta\).
It is nonzero since \(V>0\). Substitute \(X=2Y\) and apply the
measure with \(r=\gamma/2,d=4\). This gives
\(q_1\ll_\epsilon R^{20+4\epsilon}\), proving the gap.
Iterate over every second order to obtain the count.

### A four-point determinant without a rationality hypothesis

For orders with \(o(n^{-3})\) error, four successive q values
satisfy \(q_4\gg q_1\sqrt{q_2}\). Form the integer determinant
with columns \(q^2,1,pq,p^2\). Transform the last two to
\(q(p-\theta q)+A\) and \((p-\theta q)^2\) by column additions
in reverse order. Their entries are
\(-B/q+o(1/q)\) and \(A^2/q^2+o(1/q^2)\).
The leading determinant in absolute value is
\[
 BA^2\frac{(\sum_i q_i)\prod_{i<j}(q_j-q_i)}{\prod_i q_i^2}
 \asymp \frac{q_4^2}{q_1^2 q_2}.
\]
The formula follows by multiplying each row by \(q_i^2\)
and using the Vandermonde determinant with degrees \(0,1,2,4\).
The comparison uses the dyadic spacing. Every error term is
little-oh of the same scale by the rearrangement inequality.
The determinant is a nonzero integer eventually. This proves
the gap and gives the \(O(\log\log N)\) count unconditionally
at this stricter error threshold.

### Reduced denominators after complete cancellation

When \(2n<m<3n\), every prime \(2n<p<m\) satisfies
\(pZ\equiv2\bmod p\). Indeed \(p\) occurs once in \(H_{m-1}\).
The factors \(m+1,\ldots,m+n\) all lie between p and \(2p\),
so the coefficients of P are p-integral, as is every remaining
term in the expression for \(Z/2\). Hence along any sequence
converging to gamma,
\[
 \log\operatorname{den}Z\ge(\theta-2-o(1))n .
\]
The [symbolic checks](gamma_laurent_check.py) compare the
two expressions for the center and verify its expansion.
