# 固定比例区间内的一次前缀判据

以下用[六阶网格和跨界估计](gamma_eighth_grid_zh.md)及[部分和估计](gamma_eighth_prefix_zh.md)的局部构造，包含有限矩阵计算的依赖。在允许把窗口比例放大到固定常数后，可把[二次前缀条件](gamma_bernoulli_doublepositive_zh.md)改为一次。

具体地，存在绝对常数 \(0<c<C\)。若 \(\gamma\) 无理，则沿某个 \(X\to\infty\) 的序列有支撑于 \([cX,CX]\) 的整数权重 \(w_n\)，满足
\[
 s=\sum w_n>0,\quad \prod n^{w_n}=1,\quad \sum w_n f_n\in\mathbb Z,
 \quad 0\le \sum_{n\le m} w_n\ll s\log X,\quad
 \sum w_n/n^2\le X^{-1/2}.
\]
这里 \(f_n=H_n-1/(2n)\)。反向由[正性积分](gamma_bernoulli_oddpositive_zh.md)立即成立。

## 任意小有理投影的局部代价

写 \(L_X=\operatorname{lcm}(1,\dots,\lfloor X\rfloor)\)。设 \(L_Xr\in\mathbb Z,\ |r|\ll X^{-5}\)。则存在固定正整数 \(D\) 使 \(Dr\) 是某个整数列的调和投影，其质量、对数和、倒平方和均为零，支撑在 \([c_0X,C_0X]\) 内，最大部分和为 \(O(X(\log X)^b)\)，其中 \(c_0,C_0,b>0\) 固定。

证明使用 \(h=6\)。取 \(Y=\lfloor X/\log X\rfloor\)。对每个超过 \(Y\) 的最大素数幂 \(P=p^k\le X\)，选择 \(|a_P|\le P\) 使 \(r-a_P/P\) 在 \(p\) 处为整数。把 \(1/P\) 改为 \(t/(tP)\)，其中 \(tP\in[2X,5X]\)，\(t\) 与 6 互素或选择与所用步长互素即可。具体对奇 \(P\) 取奇 \(t\) 和步长 2，对二次幂取 \(3\nmid t\) 和步长 3。每个终点的来源数至多 \(O(\log X)\)。

照[短差分消去大素数幂](gamma_eighth_fixed_zh.md)把 \(1/(tP)\) 换成六阶差分，其余分母均整除 \(L_Y\)。每个输入系数为 \(O(X(\log X)^{O(1)})\)，故第一轮投影绝对值为 \(O(X^{-5}(\log X)^{O(1)})\)。由[局部性](gamma_eighth_prefix_zh.md)，每个截面收到的部分和总量为 \(O(X(\log X)^{O(1)})\)。此处两种步长均适用，因为固定层和放大插值只用有理伸缩、有界平移及固定个数素数的 \(O(\log\log X)\) 次迭代。

对余量 \(r_0\) 用[分摊整数部分](gamma_eighth_prefix_zh.md)。为覆盖二次幂，除奇数步长起点对应的 \(e_{n,2}=\prod_{i=0}^6(n+2i)\) 外，再用 \(3\nmid n\) 的 \(e_{n,3}=\prod_{i=0}^6(n+3i)\)。对每个二次幂 \(q\le Y\) 取 \(u=q2^l\in[2Y,4Y]\)，所有 \(j\in\mathcal J\) 与 6 互素，所以 \(ju\) 不在分界点上。用同一危险点间距论证，\(u-18,u\) 至少一侧可用。故所有可用分母的最小公倍数是 \(L_Y\) 的倍数。分摊后每个系数除以共同倍数 \(L\) 的绝对值至多
\[
 O\left(Y^7|r_0|/Y+Y^8/L\right)=O(X(\log X)^{O(1)}).
\]
分解成 \(1/j\) 的整组合及展开六阶差分时只再损失固定次对数。所有这些差分的实现均消去倒平方和。取统一清分母常数 \(D\) 即得引理。

## 给正基准留出余量

沿下方收敛分数 \(p/q\)，记 \(e=q\gamma-p\)。取 \(u=\lceil(q^{-1/2}/e)^{2/3}\rceil,\ S=uq,\ a=up,\ \delta=ue\)。于是 \(\delta\asymp S^{-1/2}\)。取 \(R=S/\delta,\ X\sim2\sqrt{R\log R}\)，有 \(S=X^{4/3+o(1)}\)。

取 \(A=\lfloor X/15\rfloor,\ B=\lfloor X/4\rfloor\)，以及 \(L=2^j\) 满足 \(\lambda X\le L<2\lambda X\)，其中 \(0<2\lambda<\min(c_0,1/16)\) 固定。以 \(D_n=z^n-z^{2n}\) 写
\[
 P_0=Sz^L+vD_A+(jS-v)D_B .
\]
当 \(v=0,jS\) 时，\((S\gamma-F(P_0))/\delta\) 的极限为 \(16/(128\log2)\) 和 \(225/(128\log2)\)，一小于一，一大于一。按实插值后取整，得 \(0<v<jS\) 及余量 \(a-F(P_0)=O(X^{-2})\)。

在 \(n=\lfloor X/3\rfloor\) 用 \(\Delta^i D_n,\ i=1,2,3\) 依次舍入余量。由 \(F(\Delta D_n)=1/(4n(n+1)(2n+1))\)，各级投影绝对值为 \(\asymp X^{-i-2}\)。整数系数均为 \(O(X)\)，末余量为 \(O(X^{-5})\)。乘二后分母整除 \(L_X\)，故可用上节引理，原列相应乘 \(2D\)。

全部修正都在 \(L\) 以后，部分和 \(O(X(\log X)^b)=o(S)\)，而原列从 \(L\) 开始部分和至少为 \(S\)。倒平方和为 \(O(S\log X/X^2)=o(X^{-1/2})\)，由分部求和得到。该构造依赖下方收敛分数的无穷性。
