# 保持最高实精度时指数向量之间的最小距离

取[对齐结论](gamma_fredholm_centered_alignment_zh.md)的全精度条件。若两组不同的整数向量 \(a,b\) 在同一 \(n\) 层都满足该条件，沿下标趋于无穷有
\[
 \sum_{j=1}^n|a_j-b_j|\ge 4^{n-o(n)}.
\]
这个指数是准确的。由[高阶差分](gamma_fredholm_centered_minimum_zh.md)，将原始 \(a\) 加上 \(v^{(n)}\) 保持两项条件，距离恰为 \(\binom{2n}n/2\)。当 \(n=(p^e+p^{e-1})/2\) 时，该扰动还改变模 \(p\) 的余数。

## 证明

记 \(z=a-b\)，\(k\) 为首个非零奇次矩次数。按前篇 \(k=2n-o(n)\)。考虑整系数多项式
\[
 F(X)=\sum_{j=1}^n z_j(X^{n+j}-X^{n-j}).
\]
代入 \(X=e^t\) 可见它在 1 处的消失阶为 \(k\)。设它在 \(-1\) 处的消失阶为 \(l\)，则
\[
 F(X)=(X-1)^k(X+1)^l Q(X),\qquad
 Q\in\mathbb Z[X],\quad Q(-1)\ne0,\quad l\le2n-k.
\]
在 \(-1\) 处取第 \(l\) 个 Taylor 系数，得到
\[
 2^k\le |F^{(l)}(-1)|/l!\le 2\binom{2n}{l}\sum |z_j|.
\]
由 \(l=o(n)\) 知二项式仅贡献 \(\exp(o(n))\)。这一论证不需预印本假设。

因此在这一误差尺度若要求相对原始权重的指数改变量严格低于 \((4-\epsilon)^n\)，则充分大时只能取原向量。相比之下，沿[同时对齐的子序列](gamma_fredholm_centered_kronecker_zh.md)可用 \(4^{n+o(n)}\) 的改变量达到任意局部极限，取多素数对齐时保留前文假设。
