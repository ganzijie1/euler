# 调和数方形网格在一段阶数上的公分母

取[原笔记的方形网格](euler-mascheroni-exponential-period.md#L22636)
\[
 D_L=(2L)!/2,\quad w_i=(-1)^{L-i}\binom{2L}{L-i}i^{2L},\quad
 h_i=H_i-1/(2i),\quad R_L=D_L^{-2}\sum_{i,j=1}^L w_iw_j(h_i+h_j-h_{ij}).
\]
这里 \(H_n=\sum_{k=1}^n1/k\)。记 \(q_L\) 为 \(R_L\) 的既约分母。对每个固定 \(0<\rho<1\)，有
\[
 \liminf_{N\to\infty}\frac{\log\operatorname{lcm}_{\rho N\le L\le N}q_L}{N\log N}\ \ge\ \frac43.
\]
原网格实误差为 \(\exp(-\lambda L+o(L))\)，其中 \(0<\lambda<\infty\)。故整段统一清分母会使每项误差都发散。结论允许各个素数在不同阶数出现。

## 素数在 \(L=ap+1\) 时的贡献

设 \(a\ge1\)，素数 \(p>4(a+1)^2\)。置
\[
 c_u=(-1)^u\binom{2a}{a-u},\qquad
 T_a=\sum_{1\le u,v\le a}c_uc_v
 \left(4h_{uv}-\frac{\mathbf 1_{u=v}}{uv}\right).
\]
则
\[
 p^2D_L^2 R_L\equiv -T_a\pmod p.
\]
因 \(L<p^2,\ L^2<p^3\)，乘 \(p^2\) 后 \(H_i,H_j\) 不贡献，\(H_{ij}\) 留下 \(H_{\lfloor ij/p^2\rfloor}\)。各半单位修正项由权重中的幂消去分母。按 \((1+X)^{2L}\equiv(1+X^p)^{2a}(1+X)^2\) 展开，除指标 1 外，有效的指标仅为 \(up\pm1\)，\(1\le u\le a\)，权重均为 \((-1)^a c_u\) 模 \(p\)。指标 1 与任意指标的乘积都不到 \(p^2\)。对于 \(u\ne v\)，四个符号组合的商向下取整有两个 \(uv\)、两个 \(uv-1\)。对于 \(u=v\)，两个异号积均为 \(u^2p^2-1\)，故只有一个 \(uv\)。这给出上式。若 \(p\) 不整除 \(T_a\) 的分子，则
\[
 v_p(q_L)=4a+2.
\]

## 剩余有理数最终非零

置 \(b_u=c_u/\binom{2a}a\)，则 \(\sum_{u=1}^a b_u=-1/2\)。有
\[
 \sum_{u=1}^a b_u\log u\ge0.
\]
事实上 \(1+2\sum b_u\cos(u\theta)\) 是 \((2-2\cos\theta)^a\) 归一到平均值 1 的密度。对 \(0<r<1\)，以该密度平均 Poisson 核 \((1-r^2)/(1-2r\cos\theta+r^2)\)，结果 \(1+2\sum b_u r^u\) 随 \(a\) 递减。每次增加一次幂相当于再乘一个关于 \(\cos\theta\) 递减的权重并归一化，和递增的 Poisson 核协方差非正。故此平均至多为 \(a=1\) 时的 \(1-r\)。在 \(\log u=\int_0^\infty(e^{-t}-e^{-ut})dt/t\) 中令 \(r=e^{-t}\) 即得。

由原文的积分式，\(0<\gamma+\log n-h_n\le1/(12n^2)\)。因此
\[
 \frac{T_a}{\binom{2a}a^2}
 \le\gamma-4\sum b_u\log u+
 \frac{\zeta(2)^2}{3}-\sum_{u=1}^a\frac{b_u^2}{u^2}.
\]
最后一和趋于 \(\zeta(2)\)，因固定 \(u\) 时 \(|b_u|\to1\) 且 \(|b_u|\le1\)。由 \(\gamma+\zeta(2)^2/3<\zeta(2)\)，充分大的 \(a\) 皆有 \(T_a<0\)。其既约分子绝对值的对数为 \(O(a^2)\)，因分母整除 \(2\operatorname{lcm}(1,\ldots,a^2)\)，且求和式给出 \(|T_a|\le e^{O(a)}\)。
## 从各阶数收集素数

固定 \(\rho<\beta<1,\ 0<\epsilon<1/6\)，取
\(N^{2/3+\epsilon}<p\le N^{1-\epsilon}\)。对每个 \(p\) 考虑所有 \(\beta N\le ap\le N-1\) 的正整数 \(a\)。它们一致趋于无穷且满足 \(4(a+1)^2<p\)。若至少一个 \(a\) 给出非零剩余，公分母中 \(p\) 的指数至少是 \(4\beta N/p\)。

否则称该素数例外。对每个例外素数，至少 \(\gg_\beta N/p\) 个分子被它整除。将每个分子所含的素数的对数相加，有
\[
 \sum_{p\ {\rm 例外}}\frac{N\log p}p
 \ll_\beta \sum_{a_0\le a\le N^{1/3-\epsilon}}a^2
 \ll N^{1-3\epsilon},
\]
其中 \(a_0\) 是确保 \(T_a\ne0\) 的固定常数。用 \(\sum_{p\le X}\log p/p=\log X+O(1)\) 即得下界系数 \(4\beta(1/3-2\epsilon)\)。先令 \(\epsilon\) 趋零，再令 \(\beta\) 趋一，结论成立。
## 所有固定幂次合并

上面的 \(4/3\) 可提高到 \(8(1-\log2)\)。对任意 \(k\ge1\)，设 \(m=p^k,\ L=am+1,\ p>4(a+1)^2\)。同一计算给出
\[
 p^{2k}D_L^2R_L\equiv-T_a\pmod p .
\]
这里使用 \(L^2<p^{2k+1}\)，并把权重计算中的 \(X^p\) 换为 \(X^m\)。若右侧非零，分母指数为
\[
 2v_p(D_L)+2k=4a(1+p+\cdots+p^{k-1})+2k .
\]
对每个固定 \(k\) 取
\[
 N^{2/(2k+1)+\epsilon}<p\le N^{1/k-\epsilon},\qquad
 \beta N\le ap^k\le N-1 .
\]
不同 \(k\) 的素数区间互不相交。对区间内的 \(p\)，一致有 \(p/a^2\to\infty\)。将素数再分到 \(P<p\le2P\) 中，例外素数满足
\[
 \sum_{p\ {\rm 例外}}\frac{N\log p}{p^k}\ll_\beta (N/P^k)^3,
 \qquad
 \sum_{p\ {\rm 例外}}\frac{\log p}{p}\ll_{\beta,k}
 \frac{N^2}{P^{2k+1}} .
\]
第二式对所有分段求和为 \(o(1)\)。有贡献的素数的分母指数至少为 \(4\beta N/p\)。先合并任意有限多个 \(k\)，再令 \(\epsilon\to0,\ \beta\to1\)，最后增加幂次数目，系数得到
\[
 4\sum_{k\ge1}\left(\frac1k-\frac2{2k+1}\right)=8(1-\log2).
\]



