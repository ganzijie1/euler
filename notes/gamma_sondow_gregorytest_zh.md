# 同次数 Gregory 小数部分与整数积分判据

设 \(G_n=\sum_{j=1}^n g_j/j\) 为[Gregory 有理截断](gamma_sondow_gregorycone_zh.md)，\(p_n=\int_0^1\prod_{j=1}^n(1-u/j)du\)。令
\[
 b_n=\lfloor nG_n\rfloor,\qquad x_n=nG_n-b_n .
\]
当 \(x_n\ge108/n,\ n\ge10\)，存在双次数 n 的非负整数 Bernstein 多项式 H，逐整数对数系数为零，且
\[
 0<x_n<J(H)=n\gamma-b_n<x_n+p_n.
\]
这是将[显式舍入](gamma_sondow_balancecone_zh.md)应用于 \(A=n,\ B=b_n\) 的直接结果。最简有理部分为整数，不再含直接截断的素数平方。系数可由 G 的正表示开始，按该文给出的行列求和、整数取整和余量分配公式构造。

**判据。** \(\gamma\) 无理等价于存在无穷多个奇数 n 组成的序列，满足 \(x_n\ge108/n\) 且 \(x_n\to0\)。充分性由上式和 \(p_n\to0\) 得到。必要性使用无理旋转 \(2\gamma\) 的稠密性。给定任意 \(0<\epsilon<1/3\)，取任意大的奇数 n 使 \(\epsilon<\{n\gamma\}<2\epsilon\)，而 \(n(\gamma-G_n)<p_n<\epsilon/2,\ 108/n<\epsilon/2\)，则 \(\epsilon/2<x_n<2\epsilon\)。

更直接地，若 \(\gamma=a/b\) 是既约有理数，则 \(x_n\) 只可能从下方趋近 \(1/b,\ldots,1\) 中的数。在 \(b\mid n\) 时它趋向 1。因而仅仅证明 \(nG_n\) 到最近整数的距离沿子列趋于零仍不够，必须区分方向。

## 用已有夹逼给出的有限尺度

采用[贝塞尔整数夹逼记录](gamma_fourteen_half_million_bound_zh.md)中的 \(a/b<\gamma<c/d\)。记 \(K=48168058\)，则
\[
 2^{-K}\le b\gamma-a<1/d\le2^{1-K},\quad
 2^{-K}\le c-d\gamma<1/b\le2^{6-K}.
\]
对 \(n\ge2^{2K-22}\)，上面两个正值均存在同双次数 n、非负整数 Bernstein 系数和逐整数对数消失的表示。这里两侧质量为 b 与 \(-d\)，允许双次数高于质量的绝对值。

证明只需 \(p_n\le1/H_n\)，由 \(1-u/j\le e^{-u/j}\) 直接得到。此时 \(H_n\ge\log n>2^{25}\)，而 \(b,d<2^K\)。故对每个形式，改用有理 Gregory 上下界时损失均小于 \(2^{-K-3}\)，剩余空间大于 \(108/n\)。应用[整数舍入](gamma_sondow_balancecone_zh.md)即可。这里使用的是以前一次运行的整数验证结果，未展开巨大次数的系数表。

## 同次数与质量的情形

还可以在充分大的任意一段连续奇数中找到一个同次数证书。具体地，任取 \(b\) 个连续奇数，首项至少
\(\exp(2^K)\)。则其中有 n 满足
\[
 108/n<x_n,\qquad 0<n\gamma-b_n< 8/b .
\]
从首个奇数 \(n_0\) 起，比较 \(n_0\gamma+2j\gamma\) 与 \(n_0\gamma+2ja/b\)，其中 \(0\le j<b\)。后者模 1 的间距至多 \(2/b\)，前者向上偏离小于 \(2/d<1/b\)，由记录中 d 与 b 的位数得到。取后者小数部分在 \([3/b,5/b]\) 的一项，前者小数部分在 \([3/b,6/b]\)。因 \(n(\gamma-G_n)<p_n\le2^{-K}<1/b\)，所需结论成立。这里有无穷多个 n，但误差上限 \(8/b\) 固定。
