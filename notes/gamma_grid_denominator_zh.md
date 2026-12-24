# 素数幂网格中最简分母的大小

沿用[端点归一化](gamma_normalized_grid_zh.md)中的 \(Z_a\)。令 \(p\to\infty,\ N=p^r,\ p\le(\log N)^A\)，\(A>0\) 固定。这覆盖了 \(r=p-c\) 的变号区域。令 \(m=(p-1)/2\)，对模 \(p\) 单位 \(x\) 记 \([x]\in\{1,\dots,m\}\) 为正负号代表。取
\[
 Z=\sum_{a=1}^m (n_a/H) Z_a,\quad n_a\in\mathbb Z_{\ge0},
 \quad H=\sum n_a>0,\quad D=\operatorname{den}(Z).
\]
对每个 \(u\in\{1,\ldots,m\}\) 定义 \(t_u=\min\{j\ge1:n_{[ju]}>0\}\)，显然 \(t_u\le m\)。则一致有
\[
 \log D=\frac{2N}{p-1}\sum_{u=1}^m\frac1{t_u}
   + O_A\left(\frac Np+p^2\log(2H)\right).
\]
特别地，单个端点满足
\[
 \log\operatorname{den}(Z_a)\sim 2N\log p/p
\]
且结论关于 \(a\) 一致。若 \(\log H=o(N\log p/p^3)\)，任意凸组合也至少有这个主项大小的分母对数，因为固定任意一个支撑点 \(a\)，有 \(t_u\le[a/u]\)，而后者排列了 \(1,\ldots,m\)。

## 大素数的贡献

显式公式给出
\[
 H Z=H\frac{pH_{p-1}}{p-1}
 -\frac{p^2}{2(r-1)(p-1)}
 \sum_{\substack{p<k<N\\ p\nmid k}}\frac{n_{[k]}}k .
\]
考察 \(\ell>N/(m+1)\) 的素数。它大于 \(\sqrt N,p,r\)，且只可能在各项分母中出现一次。对 \(u=[\ell]\)，记 \(J=\lfloor N/\ell\rfloor\le m\)。有关部分为
\[
 \frac1\ell\sum_{j=1}^J\frac{n_{[ju]}}j.
\]
当且仅当 \(\ell\le N/t_u\) 时此和非零。若非零但约掉了 \(\ell\)，则 \(\ell\) 整除正整数
\(\operatorname{lcm}(1,\ldots,J)\sum_{j=1}^J n_{[ju]}/j\)。其对数为 \(O(p+\log H)\)。按 \(u,J\) 分组，所有这些损失共 \(O(p^3+p^2\log H)\)。从 \(HZ\) 返回 \(Z\) 对分母对数的影响至多为 \(\log H\)。

对更小的素数，最小公倍数 \(\operatorname{lcm}(1,\ldots,N)\) 中相应部分的对数为 \(O(N/p+\sqrt N\log N)\)，直接用 Chebyshev 估计即可。外部有理系数至多另添 \(O(p+\log r)\)。这些误差中的固定次幂 \(p^3\) 与 \(\sqrt N\log N\) 均可由 \(O_A(N/p)\) 吸收。

对每个 \(u\) 在两个剩余类 \(\pm u\) 上求区间 \((N/(m+1),N/t_u]\) 内素数的对数和。由 [Siegel–Walfisz 定理](https://kskedlaya.org/ant/chapter-11.html)及分部求和，因模数至多为端点对数的固定次幂，主项为区间长度的 \(2/(p-1)\) 倍，全部误差合计为 \(o_A(N/p)\)。扣掉下端点合计 \(N/(m+1)\)，得到所述估计。

## 表示一个固定有理数的代价

只用 \(N/2<\ell<N\) 便有更直接的必要条件。若 \(D\) 有界，则每个 \(n_a>0\) 都必须被这个区间内 \([\ell]=a\) 的全部素数整除。所以
\[
 \log H\ge (1-o(1))N/(p-1).
\]
这里不要求 \(H\) 在 \(p\) 处整。即使误差异号，精确插值所需的有理系数也可能非常复杂。若假设 \(\gamma\) 有理，这个下界同样适用于表示它的方案。还没有与之相反的上界。

## 两个节点的共同分母因子

记 \(D_a=\operatorname{den}(Z_a)\)，取 \(1\le a<b\le m\)。在整数格
\[
 \Lambda=\{(x,y)\in\mathbb Z^2:ay\equiv bx\bmod p\}
\]
中取非零向量的最小无穷范数 \(\lambda\)。则 \(\lambda\ge2\)，且一致地
\[
 \log\gcd(D_a,D_b)=\frac{2N}{(p-1)\lambda}\log p+O_A(N/p).
\]

事实上，上述大素数计数中，两端同时出现的条件是
\(\ell\le N/\max([a/u],[b/u])\)，其中 \([a/u]\) 指模 \(p\) 乘逆元再取正负号代表。因为每个单节点的 \(n_a=1\)，且 \(J\le m\)，每端只可能出现一个倍数，故不会约掉。于是只需计算
\[
 \sum_{j=1}^m \frac1{\max(j,[bj/a])}.
\]
这是格内 \(0<x\le m,\ |y|\le m\) 的非零点按范数倒数加权的和。取最短向量 \(v\)，正向取第一坐标为正。其直线上的贡献为
\(H_{\lfloor m/\lambda\rfloor}/\lambda=(\log p)/\lambda+O(1)\)。
对 \(\lambda\le t\le m\)，盒中其他点 \(w\) 满足
\(0<|\det(v,w)|\le2\lambda t\)，且行列式是 \(p\) 的倍数。每个行列式对应一条平行线，其上至多 \(1+2t/\lambda\) 个点。所以直线外点数为 \(O(t^2/p)\)。按二倍区间求和，倒数权总贡献为 \(O(1)\)。这给出公式。

若 \(Z=(n_a Z_a+n_b Z_b)/H\) 且 \(n_a,n_b>0\)，\(H=n_a+n_b\)，则
\[
 \log H+\log D\ge
 \frac{2N\log p}{p-1}(1-1/\lambda)-O_A(N/p).
\]
因为 \(D_a\mid D\,n_a D_b\)，再取对数即可。尤其对 \(a=1,b=2\)，\(\lambda=2\)，所以若最终分母有界，插值系数的分母至少有 \(\exp((1-o(1))N\log p/p)\) 的量级。在 \(r=p-5\) 时这两个节点分别位于 \(\gamma\) 的两侧，由[阈值展开](gamma_normalized_grid_zh.md)将 \(h'(1/p)\) 改成 \(h'(2/p)\) 可见。

## 变号区域的固定有理函数权重

取 \(r=p-c\)，其中整数 \(c\) 固定。支撑点是有限个固定正整数，权重 \(\alpha_a\) 为 \(1/p\) 的固定有理函数，有理系数，非负且总和为 1。此时总有
\[
 |Z-\gamma|\gg p^{-3}.
\]
因此清分母的误差趋于无穷。

令 \(t=1/p,\ d=c+1,\ \delta=2\gamma-1\)。写
\(\sum_a\alpha_a a=A_0+A_1t+O(t^2)\)，
\(\sum_a\alpha_a a^2=B_0+O(t)\)。
由有界性在原点去掉可去奇点，三个系数都是有理数且 \(B_0>0\)。用
\[
 h'(x)=-\delta+x+(1-2\zeta(3))x^2+O(x^3)
\]
及端点公式，有
\[
 2(p-1)(1-dt)(Z-\gamma)=
 (A_0-1/6-d\delta)t+
 \big(A_1+d/6+(1-2\zeta(3))B_0\big)t^2+O(t^3).
\]
第二个系数由 [Apéry 定理](https://webspace.science.uu.nl/~beuke106/getaltheorie/getalscript.pdf#page=127) 非零。因此即使第一个系数恰巧消失也得到下界。权重公分母至多按 \(p\) 的固定次幂增长，故可用前面的分母估计。此论证未处理随 \(p\) 自由调整的权重。
