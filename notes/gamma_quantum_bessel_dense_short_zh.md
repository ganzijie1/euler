# 二次下标范围内指定基点

固定有理数 \(r\)。对充分大的偶数 \(D\)，[有理点差值定理](gamma_quantum_bessel_dense_pair_zh.md)中实现 \(E(1)=\gamma-r\) 与前 \(D\) 个倒数矩为零的权重可以取在 \(O(D^2)\) 内。存在公共分母 \(B\) 使
\[
 \log\big(B(1+\sum |w_j|)\big)=O_r(D\log D).
\]

记 \(m=D+1\)，由 Bertrand 定理取 \(16m<p<32m\) 的素数。令 \(\delta_j\) 为第 \(j\) 个单位向量，\(T_i\delta_j=\delta_{ij}\)。对 \(1\le i\le m\) 置
\[
 L_i(X)=\prod_{1\le k\le m,\ k\ne i}\frac{i(1-kX)}{i-k},
 \qquad Z=\sum_i L_i(0)\delta_i,\qquad y_i=L_i(0)-L_i(p).
\]
这是节点 \(1/i\) 的插值基。故 \(Z\) 质量为 1，前 \(D\) 个倒数矩全零。又 \(\sum y_i=0,\ \sum y_i i^{-l}=-p^l\) 对 \(1\le l\le D\) 成立。所有 \(y_i\) 在 \(p\) 处被 \(p\) 整除。

取
\[
 W=\delta_1+\sum_i y_i\left(\delta_{pi}-(T_i-I)Z\right).
\]
则质量为 1，前 \(D\) 个倒数矩为零。因每个括号的对数和为 \(\log p\)，总对数和也为零。逐项模 \(p\) 有 \(W\equiv\delta_1\)。以 \(A(W)=\sum W_j h_j\) 表示调和值。因下标小于 \(p^2\)，有 \(A(W)\in\mathbb Z_p\)。

## 分别调节奇下标和与调和值

取
\[
 U=\sum_{i=1}^{m+1}(-1)^{m+1-i}\binom m{i-1}i^D(\delta_{2i}-\delta_i).
\]
差分使对数和和前 \(D\) 个倒数矩为零，质量也为零。奇下标和 \(o(U)\) 非零，因为只有奇数 \(i\) 贡献，符号相同。令 \(W'=W+(p/a)U\)，从 \(a=1,2,\ldots,\lceil 4p|o(U)|\rceil+10\) 中选与 \(p\) 互素者，使 \(2o(W')\notin\mathbb Z\)。例如在区间 \((2p|o(U)|,4p|o(U)|+10]\) 选两个不同的此类整数，所得两个值之差非零且绝对值小于 1。

用[单位步长证明](gamma_quantum_bessel_dense_unit_zh.md)中 \(q=3\) 那一半的整数向量 \(V\)。它由 \(\delta_{3i}-\delta_i\) 的组合构成，故奇下标和为零。质量、对数和、前 \(D\) 个倒数矩均为零，调和值为 3 的非负整数次幂，下标不超过 \(12m+3<p\)。因此
\[
 p A(T_p V)\equiv A(V)\not\equiv0\pmod p
\]
由 \(ph_{pi}\equiv h_i\bmod p\) 直接得到。最后取
\[
 w=W'+\frac{r-A(W')}{A(T_p V)}T_p V.
\]
因 \(p\) 充分大，系数在 \(p\mathbb Z_p\) 中，故模 \(p\) 的条件保持。所有要求由此满足。

## 消去大素数后再作最后一次相除

插值系数的公共分母整除 \(D!\)，分子在该分母下至多 \(e^{O(D\log D)}\)，从乘积式及二项式系数可见。\(U,V,a\) 均有同一量级的上界。调和和式中却出现所有较小素数。为避免直接取到 \(p^2\) 的最小公倍数，先对 \(X=a(D!)^2W'\) 与 \(X=T_p V\) 两个整数向量分别做以下操作。

按从大到小的顺序遍历 \(p<\ell<p^2\) 中的素数，取 \(k=\lceil\ell/3\rceil\)，令
\[
 J_\ell=\sum_{j=0}^m(-1)^j\binom mj(k-j)^D(\delta_{3(k-j)}-\delta_{k-j}).
\]
各下标在 \(1,\ldots,p^2-1\) 内，因为 \(p^2\equiv1\bmod3\)。质量、对数和、前 \(D\) 个倒数矩、奇下标和均为零。仅最大下标 \(3k\) 跨过 \(\ell\)，且 \(3k\) 不等于 \(\ell\)。故
\[
 \ell A(J_\ell)\equiv k^D\not\equiv0\pmod\ell.
\]
最大下标至多 \(\ell+2\)，其中 \(\ell+1\) 为偶数，若 \(3k=\ell+2\) 则它被 3 整除。因而没有更大的素数进入分母。取 \(0\le t_\ell<\ell\) 使得 \(X\leftarrow X+pt_\ell J_\ell\) 后 \(\ell A(X)\equiv0\bmod\ell\)。此式可解，因为所有下标小于 \(\ell^2\)。每步改变量在 \(p\) 处逐项被 \(p\) 整除，调和值在该处整。

操作结束后把第一个向量除回 \(a(D!)^2\)，用这两个更新后的向量替换最后公式里的 \(W',T_p V\)。原先的奇下标和与所需的 \(p\) 进性质都保持。各步系数不超过 \(p^3\)，总步数小于 \(p^2\)，每个 \(J_\ell\) 的总变差至多 \(2^{m+1}p^{2D}\)。两个整数向量的调和值分母均整除
\[
 2\prod_{q\le p,\ q\ {\rm prime}} q^{\lfloor\log_q(p^2)\rfloor},
\]
其对数至多 \(O(p\log p)\)。结合系数大小，最终相除、乘回与相加均保持所述高度界。
