# 单位平移的最小权重主项

对 \(N=12m+8\)，要求整数向量满足[单位平移](gamma_elliptic_unitshift_zh.md)的全部条件，即
\[
 \sum c_n=\sum c_n\log n=0,\quad
 \sum c_n n^{-2j}=0\ (1\le j\le m),\qquad \sum c_n h_n=1.
\]
则最小的 \(\log\max|c_n|\) 为 \(2m\log m+O(m)\)。下界来自[稠密下标](gamma_elliptic_dense_zh.md)，以下给出上界。

## 先消去矩

置 \(D=2m,\ K=D+1,\ M=2K+1\)，令
\[
 v_k=\sum_{j=0}^K(-1)^j\binom Kj(k+j)^D(e_{k+j}-e_{2(k+j)}),\quad 1\le k\le M.
\]
每个 \(v_k\) 由 \(K\) 阶差分消去全部指定矩及对数，总权重也为零。记 \(d_i=h_i-h_{2i}\)，有 \(d_{i+1}-d_i=f(i)=1/(4i(i+1)(2i+1))\)。于是 \(v_k\) 的调和值是有理函数
\[
 U(x)=\sum_{j=0}^K(-1)^j\binom Kj(x+j)^D\sum_{a=0}^{j-1}f(x+a)
\]
在 \(x=k\) 的值。其分母可由 \(Q(x)=\prod_{i=0}^{2K}(2x+i)\) 清掉，记 \(R=QU\)。

在正整数上 \(U(k)=O_m(k^{-1})\)。确实 \(k^Dd_k\) 由调和数展开可写成次数至多 \(D\) 的多项式加 \(O_m(k^{-1})\)，取差分后多项式消失。因此 \(\deg R\le2K\)。

## 取留数

在 \(x=-1\)，仅 \(a=0,1\) 可有极点，二者留数都为 \(1/4\)。当 \(j=1\) 时多项式因子为零，故
\[
 \operatorname{Res}_{-1}U=\frac12\sum_{j=2}^K(-1)^j\binom Kj(j-1)^D=-\frac12,\qquad
 R(-1)=-2(2K-2)! .
\]
对 \(R\) 在 \(1,\ldots,M\) 插值，取
\[
 c=\sum_{k=1}^M
 \frac{(-1)^k k\binom{M+1}{k+1}Q(k)}{2(2K-2)!}\,v_k .
\]
调和值恰为 1。由于 \(Q(k)=(2K+1)!\binom{2k+2K}{2K+1}\)，各系数是整数且大小为 \(e^{O(m)}\)。由 \(2(M+K)=12m+8\) 得支撑和高度上界。

所以在最小权重的主项尺度上，已经能让实积分与绝对值积分的比值小到 \(\exp(-2m\log m+O(m))\)。这里总权重为零，公式本身没有产生非零的 \(\gamma\) 系数。
