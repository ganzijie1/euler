# 连续节点上的平方倒数插值

令 \(m=\lfloor\alpha n\rfloor,\ 0<\alpha<\sqrt2-1,\ x_j=(n+j)^2\)，取
\[
 w_j=\frac{x_j^m}{\prod_{k\ne j}(x_j-x_k)},\qquad
 R=\sum_{j=0}^m w_jr_{n+j}.
\]
这里 \(w_j\) 是在 \(1/x_j\) 插值并在零求值的权重。于是 \(\sum w_j=1\)，且消去 \(1/x\) 至 \(1/x^m\) 的项。

## 误差的真实尺度

令 \(d\mu(t)=2t\,dt/(e^{2\pi t}-1)\)。由 Binet 公式，
\[
 r_k-\gamma=-2\int_0^\infty\frac{d\mu(t)}{k^2+t^2}
 +\int_0^\infty\frac{d\mu(t)}{k^4+t^2}.
\]
由部分分式，
\[
 \sum_j\frac{w_j}{x_j+z}=\frac{z^m}{\prod_j(x_j+z)}.
\]
第一组积分加权后的正核积分为 \(I=\int t^{2m}\prod_j(x_j+t^2)^{-1}d\mu(t)\)。限制到 \(n\le t\le n+1\) 给出 \(I\ge e^{-O_\alpha(n)}\)。上界用 \(\prod_j x_j\ge n^{2m+2}\) 和矩
\(\int t^r d\mu(t)=2\Gamma(r+2)\zeta(r+2)/(2\pi)^{r+2}\)，得 \(I\le e^{-c_\alpha n}\)。第二组将 \(1/(x^2+t^2)\) 分解到 \(z=\pm it\)，加权后的绝对值至多
\[
 n^{-2m-2}\int_0^\infty t^{m-1}d\mu(t)
 =e^{-m\log n+O_\alpha(n)}.
\]
因此最终 \(R<\gamma\)，且 \(-\log(\gamma-R)\asymp_\alpha n\)。

## 共同的大素数

凡 \((n+m)^2/2<p\le n^2\) 的素数，在每个 \(H_{(n+j)^2}\) 中只出现单项 \(1/p\)，其余小分母项均为 \(p\) 整。所有 \(w_j\) 的分母素因子至多 \(2(n+m)\)，由平方差分解即得。所以 \(pR\equiv-1\bmod p\)。素数定理给出
\[
 \log\operatorname{den}R\ge (1-(1+\alpha)^2/2+o(1))n^2.
\]
这一分母界对所有总和为 1 且在上述区间整的有理权重都成立。因而对这组平方倒数插值，误差乘既约分母反而趋于无穷。

