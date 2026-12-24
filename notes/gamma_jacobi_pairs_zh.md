# 逐阶修正大素数对的同余

给定[二项式目标](gamma_jacobi_weighted_zh.md)，取 \(m=\lfloor N/3\rfloor\)。可加入整数权重 \(v_k,\ H\le k<m\)，使修正的加权范数为 \(O(e^{-cH})\)，同时消去[高阶列分母下界](gamma_jacobi_tail_zh.md)使用的全部同余。具体地，凡素数 \(\ell,q\) 满足
\[
 \ell\le N+1,\qquad q>N,\qquad 0\le q-\ell<m ,
\]
均使修正后的 \(x^{\ell-1}\) 系数被 \(q\) 整除。这里先假设 \(N+1\) 合数，以排除 \(\ell=q=N+1\) 的特殊情形。

## 三角结构

令 \(j=N+1-\ell\)。对 \(k=q-\ell\) 有 \(1\le j\le k\)。该位置在第 \(i\) 列的系数为
\[
 (-1)^j\binom ij\binom{\ell+i-1}i.
\]
当 \(i>k\) 且 \(i\le N\)，它被 \(q\) 整除。当 \(i=k\) 时第二个二项式模 \(q\) 为 \((-1)^k\)，第一个也是单位。故每个条件只要求第 \(k\) 个权重取指定的模 \(q\) 剩余。若 \(k<H\) 则同余自动成立。对 \(k\ge H\) 按升序处理，同一阶中不同素数对的 \(q\) 互异，故可取中心剩余，使
\[
 |v_k|\le\prod_{q>N,\ q-k\le N+1,\ q,\ q-k\ {\rm prime}} q .
\]

## 系数代价

此处 \(q-k\le N\)，而 \(q\le N+k\)。两素数位于长度 \(k\) 的移位区间。用 [Selberg 上界筛的素数对估计](https://www.ulam.ai/research/erdos852.pdf#page=2)，其数目至多
\[
 \ll \frac{k}{(\log k)^2}\prod_{p\mid k,p>2}\frac{p-1}{p-2}
 \ll \frac{k\log\log k}{(\log k)^2}.
\]
奇数 \(k\) 无解。对偶数 \(k\)，筛去 \(q(q-k)\) 的小素因子时，任意平方自由模数下每个禁用剩余类在移位区间中的计数误差仍至多为 1，故上界与起点无关。乘积由 Mertens 估计得出。由于 \(k\ge H\)，一致有 \(\log(1+|v_k|)=o(k)\)。而
\[
 J(y^k(1-y)^{N-k})^2\le (k/N)^k\int_0^1y^{k-1}dy\le 3^{-k}/k
\]
由取出一份 \(y^k(1-y)^{N-k}\) 的最大值得到。乘以权重代价 \(\sqrt M\) 后求和即证。

这些同余是高阶修正的必要条件。它们仍容许非零的对数系数。

