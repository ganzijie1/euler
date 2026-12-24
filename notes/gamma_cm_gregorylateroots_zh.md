# 末段修正必须保留至少 N log log N / log N 个次数

沿用[辅助多项式](gamma_cm_gregorylatebarrier_zh.md)的记号。设 \(E\ne0\) 消去对数，\(D=N-1-r\)。若 \(\|P\|_{[0,1]}\le1\)，则
\[
 D\ge\frac N{\log N}\left(\log\log N-O(\log\log\log N)\right).
\]
同样适用于 \(\log\|G\|_1=O(D)\)。由[合并构造](gamma_cm_gregorylateupper_zh.md)，存在性上界与此相差至多一个 \(\log\log N\) 因子。

## 逐个隔离下标

记 \(L=\log N,\ l=\log L,\ Y=L/l^5,\ B=Nl^3/L\)。只需考虑 \(D\le2Nl/L\)。由区间范数经 Chebyshev 展开，\(\log\|G\|_1=O(D)\)。由[取值公因子](gamma_cm_gregorylateupper_zh.md)，可取一个素因子都不超过 D 的正整数 U，使每个 \(R(a)/U\) 为整数，且
\[
 \log\max_{1\le a\le N}|R(a)/U|
 \le D\log(N/D)+O(D)=O(Nl^2/L)=o(B).
\]
令素数 \(q>N/Y\)，且 N 到最近 q 倍数的距离大于 \(2B+2\)。考虑所有正倍数 \(a=iq\le N\) 的端点距离
\(m(a)=\min(a-1,N-a)\)。不同下标的距离之差的绝对值至少为 \(2B\)。同侧时差至少 q，异侧时为 \(|a+a'-N-1|\)。

若有非零系数，取距离最小的非零项 a，其距离记作 m。由 \(\sum_{q\mid a} c_a=0\)，还有第二个非零项，因此 \(m+2B\le(N-1)/2\)。对
\[
 N-1-m-2B<u\le N-1-m
\]
内的素数 u，若 \(u>(N-1)/2\)，则 \(\binom{N-1}m\) 是否被 u 整除取决于 \(N-1-u<m\)。这里选取的是 \(N-1-u\ge m\)，故不整除。其余非零项距离均至少为 \(m+2B>N-1-u\)，故相应二项式被 u 整除。以 \(R(a)/U\) 代入缩放后的系数和可知，每个这样的 u 都整除 \(R(a)/U\)。由[带误差项的素数定理](https://arxiv.org/abs/2211.00840)，这些素数对数和为 \(2B+o(B)\)，矛盾。因此 q 的所有倍数下标均为 R 的根。

## 计数

对全部 \(q>N/Y\)，倍数下标互不重复，因为 \((N/Y)^2>N\)。总数为
\[
 \sum_{k\le Y}(\pi(N/k)-\pi(N/Y))
 =\frac NL(\log Y+O(1)).
\]
若 q 例外，则存在 \(1\le k\le2Y\) 使 \(|N-kq|\le2B+2\)。固定 k 时涉及的素数至多 \(O(B/(kL))\)，由相同素数定理或 Brun–Titchmarsh 不等式得到。每个 q 贡献至多 \(2k\) 个下标，故总损失 \(O(BY/L)=o(N/L)\)。剩余根数不超过 \(\deg R\le D\)，即得结论。
