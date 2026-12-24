# 无穷多个缩放同时消去误差项的有理逼近

延续[固定缩放](gamma_moment_scales_zh.md)，定义
\[
 R(z)=\prod_{r\ge1}\frac{1-z/4^r}{1-4^{-r}}=\sum_{i\ge0}b_i z^i,
 \qquad Z_n=\sum_{i\ge0}b_iY_{n,2^i}.
\]
则
\[
 Z_n=-2-\frac{1}{P_{2n}(0)}
 \sum_{k=1}^n[t^{2k}]P_{2n}(t)\frac{m_k}{\prod_{r=1}^k(1-4^{-r})}
 \in\mathbb Q.
\]
这是由 \(R(4^{-k})\) 望远镜相消得到。特别地，最简分母整除 \(((2n-1)!!)^2\prod_{r=1}^n(4^r-1)\)。

## 误差上界

有
\[
 |\gamma-Z_n|\le
 \exp\left[-\left(\frac1{\log2}-o(1)\right)(\log\log n)^2\right].
\]
事实上由 \(R(4z)=(1-z)R(z)\)，有 \(|b_i|\ll 2^{-i(i+1)}\)，且 \(\sum_i b_i 2^{2ri}=0\) 对所有正整数 \(r\) 成立。

在[原来的去角邻域](gamma_moment_block_error_zh.md)内令 \(w=\operatorname{atanh}\sqrt x\)，取 \(|\Im w|\le\sigma<1\)。任意偶数 \(m\ge2\)，对 \(\Phi(w/2^i)\) 作 \(m\) 次分部积分。全部端点项在求和后消去。由 Cauchy 估计
\(\int_0^\infty |g^{(m)}(t)| e^{\sigma t}dt\le C^{m+1}m!\)，因为 \(g\) 在 0 的奇点可去，且实半轴固定小圆盘内有指数衰减。故
\[
 \left|\sum_i b_i\Phi(w/2^i)\right|
 \le C^{m+1}m! |w|^{-m}\sum_i |b_i|2^{im}
 \le C_1^{m+1}m! |w|^{-m}2^{m^2/4}.
\]
在 \(|1-x|\le n^{-1/2}\) 的积分线上 \(|w|\gg\log n\)，取 \(m\) 为最接近 \(2\log\log n/\log2\) 的偶数。按前文系数积分，乘 \((1-x)^{-1/2}\) 后这一段的系数界还含 \(O(n^{-1/2})\)，其余积分段用原函数有界及 Cauchy 核给出指数小量。除以 \(c_n\asymp n^{-1/2}\) 即得。

此界比每个固定的负对数幂都小。仍缺在清分母后控制误差的估计，也未由该上界排除某些 \(Z_n=\gamma\)。
