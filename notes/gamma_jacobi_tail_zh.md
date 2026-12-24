# 只用高阶 Jacobi 列修正时的分母下界

在[加权目标](gamma_jacobi_weighted_zh.md)中取 \(H=\lceil N^{3/5}\rceil\)。设 \(m/N\to\delta\in(0,1)\)，若有理权重 \(v_k\) 支于 \(m\le k\le N\)，使
\[
 Q+\sum_{k=m}^N(-1)^kv_k y^k(1-y)^{N-k}
\]
消去全部对数，则其最小公分母 \(D\) 满足
\[
 \log D\ge m-o(N).
\]

据 [Baker、Harman、Pintz 的素数短区间定理](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/BakerHarmanPintz.pdf#page=1)，取素数 \(\ell\in[N-N^{0.525},N]\)，写 \(j=N+1-\ell<H\)。由于 \(\ell>(N+1)/2\)，对数中 \(\log\ell\) 的系数就是原多项式 \(x^{\ell-1}\) 的系数。目标给出的这一项为
\[
 c=\sum_{h=H}^{2H}(-1)^{h+j}\binom Nh\binom hj\binom{\ell+h-1}h .
\]
相邻项绝对值比为 \((N-h)(\ell+h)/((h+1)(h+1-j))\)，一致趋于无穷，故 \(c\ne0\)，且 \(\log|c|=O(H\log N)=o(N)\)。

每个高阶列在该位置的贡献为 \((-1)^j\binom kj\binom{\ell+k-1}k\)。所有 \(N<q\le\ell+m-1\) 的素数都整除它，因为分子含有 \(q\)，而 \(k\le N\)。故其乘积整除 \(Dc\)。用素数定理即得下界。

[指数小的实数修正](gamma_jacobi_expdistance_zh.md)中每个修正列都有前 \(m\) 个矩为零，所以转成同阶 Jacobi 坐标后只涉及这些高阶列。故若只用这种修正，不能直接在未缩放目标上取得整数权重。该限制不覆盖同时改变低阶坐标或在短向量实张成空间内取组合的做法。

