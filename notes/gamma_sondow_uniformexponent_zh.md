# 在所有大尺度上取得幂次节省等价于有限无理性指数

沿用[两组二进系数](gamma_sondow_twoblocks_zh.md)的 \(H=H(N),P,Q_i\)。令 \(M_N\) 为两组中最小的正积分，仍要求 \(1\le |C|,|t|\le H\) 且有理项为整数。定义
\[
 \Delta=\liminf_{N\to\infty}\frac{-\log M_N}{\log H}-1 .
\]
由前篇 \(\Delta\ge0\)。下文使用同一个曲线周期子空间定理。则
\[
 \Delta>0\quad\Longleftrightarrow\quad
 \gamma\text{ 无理且无理性指数 }\mu(\gamma)<\infty .
\]
若 \(\gamma\) 无理且 \(2<\mu<\infty\)，还有
\[
 \min(1,1/(\mu-2))\le\Delta\le4/(\mu-2).
\]
若 \(\mu=2\) 则 \(\Delta\ge1\)。有理数和 Liouville 数两种情形都给出 \(\Delta=0\)。

## 每个尺度的两个检验

固定 \(0<\delta\le1\)，令 \(K=\lfloor H^\delta\rfloor\)。如果
\[
 \min_{1\le c\le K}\|c\gamma\|_{\mathbb R/\mathbb Z}>1/(KH),
\]
则 \(M_N\le1/(KH)\)。证明只需把前篇抽屉原理中的 \(c\) 范围缩至 \([0,K]\)。没有 \(t=0\) 的近似，二进估计也排除 \(c=0\)。两次消元仍然保证至少一个绝对值不小于 \(H^{-6}\)，从而可实现为正积分。

另一方面，对于 \(1\le q\le H\)，记 \(b\) 为 \(q\gamma\) 的最近整数。若有 \(I=C\gamma+tQ_i\log2-a\)，则
\[
 \|qtQ_i\log2\|_{\mathbb R/\mathbb Z}\le qI+H\|q\gamma\|.
\]
前篇的二进估计适用，因为 \(P\mid qtQ_i,\ |qtQ_i|\le H^7\)。对任意固定 \(\eta>0\)，充分大的 \(H\) 上有
\[
 M_N\ge \frac{H^{-1-\eta}}{q^2|q|_2}-\frac Hq\|q\gamma\|.
\]
这里 \(|q|_2=2^{-v_2(q)}\)。对于下面的上界，只用 \(|q|_2\le1\)。

## 有限无理性指数给出一致节省

若 \(\gamma\) 无理且 \(\mu<\infty\)，任取 \(\nu>\mu\)，则所有正整数 \(c\) 满足 \(\|c\gamma\|\gg_\nu c^{1-\nu}\)。当 \(\delta(\nu-2)<1\) 时，第一项检验对一切充分大的 \(N\) 成立。令 \(\nu\) 趋于 \(\mu\) 得到下界。

## 极好的有理逼近迫使节省消失

对任意 \(2<\nu<\mu\)，存在无穷多个 \(q\) 满足 \(\|q\gamma\|<q^{1-\nu}\)。若 \(\nu>4\)，取 \(1<\lambda<(\nu-2)/2\)，选择 \(N\) 使 \(H=(1+o(1))q^\lambda\)。对于充分小的 \(\eta>0\)，有 \(\lambda(2+\eta)<\nu-2\)，故
\[
 Hq^{-\nu}=o(H^{-1-\eta}/q^2).
\]
于是 \(\Delta\le 2/\lambda\)。令 \(\lambda\) 和 \(\nu\) 分别趋向上端，即得 \(\mu>4\) 时的上界，包括 \(\mu=\infty\) 时的零上界。若 \(\gamma\) 有理则直接由前篇得到零。

对于 \(2<\nu\le4\)，允许第二个检验中的 \(q>H\)。这时 \(|qtQ_i|\le H^7\) 未必成立，但仍然是 \(H^{O_\lambda(1)}\)，前篇的子空间定理证明只需按这个固定高度指数调小节省。故任意固定 \(0<\lambda<(\nu-2)/2\) 都可使用同一推导，给出其余范围的上界。

这个结论说明了两种目标的差别。无穷多个尺度上的固定幂次节省即可排除有理性。要求所有充分大的尺度都有同样的节省，还会排除 Liouville 情形。当前没有证明这两种节省中的任何一种。
