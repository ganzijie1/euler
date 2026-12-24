# 带参数等权和中无法约掉的大素数

沿用[误差指数](gamma_laguerre_trace_rate_zh.md)。若 \(a>1\)，则
\[
 \liminf_{n\to\infty}\frac1n\log\operatorname{den}R_{n,m}
 \ge \sum_{1\le j<a}\frac{a-j}{j(j+1)}\ge\frac{a-1}{2}.
\]
事实上对每个 \(j<a\)，取 \((m+n)/(j+1)<p\le m/j\) 的素数，则 \(p>n\)，且 \(m+1,\ldots,m+n\) 均与 \(p\) 互素。迹项中 \(k! L_k\) 为整系数多项式，取值于代数整数，对所有根求和为整数。分母 \(k\,k!B_k=k(m+1)\cdots(m+k)\) 与 \(p\) 互素。另一方面 \(pnH_m\equiv nH_j\bmod p\) 对充分大 \(n\) 不为零。各段不交，用素数定理得结论。

设 \(d=\sqrt{1+a}\)。误差的指数衰减率为
\[
 L=\log d-1-d+a\log(d/(d-1))<\log d-1/2.
\]
这里将 \(-\log(1-1/d)\) 展开，乘以 \(d^2-1\) 后，除 \(d+1/2\) 外各项皆负。故当 \(L\ge0\) 时必有 \(a>e-1\)，且由 \(\log(1+a)<a\) 得 \(L<(a-1)/2\)。即使能无代价处理阶乘对数，单独以此分母清除有理部分，所得误差也会指数增长。

对于若干项的整数线性组合，若所有区间 \([m_i,m_i+n_i]\) 均落在 \([M,M+N]\)，\(M>N\)，则 \((M+N)/2<p\le M\) 满足
\[
 p\sum c_iR_{n_i,m_i}\equiv\sum c_i n_i\bmod p .
\]
保留非零的 \(\gamma\) 系数时，这一段素数的总对数要么由分母承担，要么由该系数承担。
