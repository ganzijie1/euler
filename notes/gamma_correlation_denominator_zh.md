# 调和数有限组合的分母指数

沿用[素数区间](gamma_correlation_strips_zh.md)的 \(m_i(N)/N\to\lambda_i>0\)，并用 \(u=p/N\) 表示归一化素数。写
\[
 v_i(u)=H_{\lfloor\lambda_i/u\rfloor},\qquad L=\max_i\lambda_i.
\]
令 \(a_i(N)\) 为对数高度 \(o(N)\) 的有理数，\(R_N\) 为分母对数 \(o(N)\) 的有理数，则有一致的表达式
\[
 \frac1N\log\operatorname{den}\left(R_N+\sum_i a_i(N)H_{m_i(N)}\right)
 =\int_0^L \mathbf1_{\sum_i a_i(N)v_i(u)\ne0}\,du+o(1).
\]
在每个固定 \(\rho>0\) 上，区间 \([\rho,L]\) 由有限个取整跳跃点分割。先去掉各跳跃点任意小的邻域。每段上 \(p\) 乘以调和数组合的剩余类来自同一个有理数。若为零，则无 \(p\) 分母。若非零，只有素因子总对数 \(o(N)\) 的例外。再剔除原始分母的素因子并用素数定理。低于 \(\rho N\) 的素数贡献至多 \((\rho+o(1))N\)，因为二次以上素数幂总贡献 \(O(\sqrt N\log N)\)。令邻域长度和 \(\rho\) 趋零，得到公式。

对固定非恒定多项式 \(P\) 的最高齐次部分 \(P_l\)，同理有
\[
 \liminf\frac{\log\operatorname{den}P(H_{m_1},\ldots,H_{m_s})}{N}
 \ge l\int_0^L\mathbf1_{P_l(v(u))\ne0}\,du>0 .
\]
在每个非零区间，除有限例外外赋值恰为 \(-l\)，最后的严格性由稠密性得到。

## 一个可求和的特例

若 \(a>b>0\)，取相差两个端点的调和数 \(H_{\lfloor aN\rfloor}-H_{\lfloor bN\rfloor}\)。积分中的集合为
\(\bigcup_{j\ge1}(b/j,a/j]\)。取 \(k=\lceil b/(a-b)\rceil\)，从 \(k\) 开始相邻区间相接或重叠，故分母的对数主项系数为
\[
 (a-b)H_{k-1}+a/k .
\]
当 \(a=b+\epsilon\) 且 \(b\) 固定时，这个系数为 \(\epsilon(\log(b/\epsilon)+\gamma+1)+O_b(\epsilon^2)\)。各个 \(\epsilon\) 都先固定后取 \(N\) 极限，未作移动区间的素数分布假设。

特别地，取 \(a=k+1,b=k\)，主项系数恰为 \(1+H_k\)。这给出纯粹由有理数分母增长率表达的 \(\gamma\)：
\[
 \gamma=\lim_{k\to\infty}\left[
 \lim_{N\to\infty}\frac{\log\operatorname{den}(H_{(k+1)N}-H_{kN})}{N}
 -1-\log k\right].
\]
该式并未给出极限的非有理性。
