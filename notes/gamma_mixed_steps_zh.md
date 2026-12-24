# 短区间中保持对数关系的正有理修正项

沿用[短区间记号](gamma_mixed_short_zh.md)，令 \(m=\lceil2N/H\rceil,\ a=\lceil N/m\rceil,\ D=\lfloor(N+H)/(m+1)\rfloor-a\)。则
\(a\sim H/2,\ D\sim H^2/(4N)\to\infty\)。对 \(1\le d\le D\) 令
\[
 z_d=\sum_{j=0}^d(-1)^j\binom dj
 \left(g_{(m+1)(a+j)}-g_{m(a+j)}\right).
\]
每个权重向量质量为零，节点乘积为 1，全部下标位于目标区间。以下推导待复核。

由 \(g_n=H_n-1/(2n)\) 的积分公式
\[
 g_n-\log n-\gamma=-\int_0^\infty e^{-nx}
 \left(\tfrac12\coth(x/2)-1/x\right)dx
\]
可得
\[
 z_d=\int_0^\infty e^{-ax}(1-e^{-x})^d
 \left[\frac1{2m}\coth\frac{x}{2m}
 -\frac1{2(m+1)}\coth\frac{x}{2(m+1)}\right]dx.
\]
方括号严格正，因 \(v\coth v\) 严格递增，故 \(0<z_{d+1}<z_d\)。

在 \(0<x\le1\) 上，方括号为
\(\frac{x}{12}(m^{-2}-(m+1)^{-2})(1+O(m^{-2}))\)，由 Taylor 级数逐项作差得到。在 \(x>1\) 上方括号有界，该段积分为 \(O(e^{-a}/a)\)。令
\(J_d=\int_0^\infty xe^{-ax}(1-e^{-x})^d dx\)，
则对 \(1\le d\le D\)
\[
 J_d=\frac{d!}{a(a+1)\cdots(a+d)}
 \sum_{j=0}^d\frac1{a+j},\qquad
 z_d\sim J_d/(6m^3).
\]
第一式对 Beta 积分求导即得。因 \(D=o(a)\)，有 \(-\log J_D=O(D\log(a/D)+\log a)=o(a)\)，而 \(m\le O(a)\)，故尾项可以一致忽略。
因此 \(z_1\asymp N^{-3}\)，且
\[
 -\log z_D\sim D\log(a/D)\sim \frac{H^2}{4N}\log(N/H).
\]
最后一步用 \(D\to\infty\) 及 \(a/D\to\infty\)，它们保证 \(\log a+\log m=o(D\log(a/D))\)。

## 所有零质量修正共用的分母

若 \(v_n\) 是区间内任意整数权，且 \(\sum v_n=0\)，则
\[
 G\sum v_n g_n\in\mathbb Z,\qquad
 G=2\operatorname{lcm}(N,\ldots,N+H).
\]
这是因为可将 \(g_n\) 换为 \(g_n-g_N\)。又
\[
 G\mid 2\binom{N+H}{H+1}\operatorname{lcm}(1,\ldots,H+1).
\]
对每个素数，设 \(p^a\) 是区间某项所含最高幂。长度 \(H+1\) 的区间中 \(p^j\) 的倍数数目至少为 \(\lfloor(H+1)/p^j\rfloor\)，在 \(H+1<p^j\le p^a\) 时还至少有一个。比较阶乘的赋值即得。故
\(\log G\le (H+1)\log((N+H)/(H+1))+O(H)=o(N)\)。
所有这种修正的非零整数线性组合绝对值至少是 \(1/G\)。这限制了修正网格的间距，仍没有排除某一个点恰巧非常接近 \(\gamma\) 的可能。
