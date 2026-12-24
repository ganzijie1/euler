# 带符号权重的端点限制

采用[整数取样](gamma_integer_dilation_zh.md)中的多项式 \(W(x)=\sum_{n=N}^M w_nx^{n-1}=x^{N-1}Z(x)\)，\(S=Z(1)\)，记 \(H=M+r-1\)，假定 \(S\ne0\)。即使允许部分和变号，也有
\[
 \log\int_0^1 |W(x)|L_r(x)\,dx
 \ge 3r\log(r/H^{5/6})-O(r+\log H)
 \qquad(r>\sqrt H).
\]

证明取 \(\eta=(r/(2H))^2\)。在 \([0,1-\eta]\) 上用 Chebyshev 外推，
\[
 |S|\le T_{M-1}\left(\frac{1+\eta}{1-\eta}\right)
 \sup_{[0,1-\eta]}|W|
 \le e^{O(r)}\sup_{[0,1-\eta]}|W|.
\]
第一步由 Chebyshev 多项式的交替极值直接得到，第二步用
\(\operatorname{arcosh}((1+\eta)/(1-\eta))=2\operatorname{artanh}\sqrt\eta\)。
Legendre 多项式正交展开和 \(|P_j|\le1\) 给出此上确界不超过 \(M^2/(1-\eta)\) 乘以区间上绝对值积分。再由[密度下界](gamma_dilation_density_zh.md) \(L_r\ge \eta^{r-1}/(r+1)\) 和[素数整除](gamma_dilation_primes_zh.md)即得。

若使用均值方差上界，则可改进阈值。令 \(N>2,\ X\sim\mathrm{Beta}(N,r)\)，记 \(J=\mathrm B(N,r)\sqrt{\mathbb E Z(X)^2}\)。使用同一个区间上的二范数版本，
\[
 |S|\le e^{O(r)}\frac M{\sqrt{1-\eta}}
 \left(\int_0^{1-\eta}W^2\right)^{1/2}
 \le e^{O(r)}\frac M{\sqrt{1-\eta}}\eta^{-(r-1)/2}
 \frac J{\sqrt{\mathrm B(N,r)}}.
\]
由 \(\mathrm B(N,r)^{-1}=r\binom{N+r-1}r\)，得
\[
 \log J\ge \frac52 r\log(r/H^{4/5})-O(r+\log H).
\]
因均值方差给出的误差上界至少为 \(J/H^{O(1)}\)，在 \(r/H^{4/5}\to\infty\) 时，这个上界不能趋零。带符号积分本身仍可能有额外抵消。
