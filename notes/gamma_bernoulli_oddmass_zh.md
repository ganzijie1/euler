# 固定质量和正次矩时绝对积分的准确量级

取[完整分母格](gamma_bernoulli_oddfullgrid_zh.md)的 \(N,A,k,J\)。在奇数 \(A\le n\le N\) 上，要求整数权重满足
\[
 \sum_n w_n n^j=1\quad(0\le j<k),\qquad
 \sum_n w_n\log n=0,\qquad
 \sum_n w_n f_n=y\in J^{-1}\mathbb Z,\quad |y|\le2 .
\]
在 \(\|w\|_1\le e^{Ck}\) 下取绝对积分
\[
 I(w)=\int_0^\infty |W(x)|g(x)dx,\quad W(x)=\sum_n w_ne^{-nx}
\]
的最小值。对充分大的固定 \(C\)，其量级为
\[
 |\gamma-y|+\frac{\log N}{N}.
\]
隐常数允许依赖 \(C\) 和 \(k/\sqrt N\) 的上下界。

## 必要下界

有 \(I(w)\ge|\gamma-y|\)。令 \(\delta=c k/N\)，其中 \(c>0\) 充分小。由矩相同，
\[
 |W(x)-e^{-x}|\le(1+e^{Ck})(Nx)^k/k!\qquad (0\le x\le\delta).
\]
右边除以 \(x\) 后在该段的积分指数小。由 Frullani 公式，\(\int_0^\infty(W(x)-e^{-x})dx/x=0\)，于是
\[
 \int_\delta^\infty W(x)dx/x=\log(1/\delta)+O(1).
\]
因 \(xg(x)\) 递增且 \(\delta g(\delta)\asymp\delta^2\)，得到 \(I(w)\gg(\log N)/N\)。

## 质量一的初始列

取 \(L=3^r\) 为首次达到 \(A\) 的三次幂。对每个 \(t=1,3,\ldots,3^{r-1}\)（只取三次幂），用 \([A,N/3]\) 内的奇数表示次数小于 \(k\) 的多项式在 \(t\) 处的取值。按[整数插值](gamma_bernoulli_oddround_zh.md)，可用整数列 \(Q_t\)，范数至多 \(e^{O(k)}\)。其指数和积分满足
\[
 \int_0^\infty|Q_t(e^{-x})|g(x)dx=O(k^2/N^2).
\]
这里 \(Q_t(e^{-x})\) 表示按节点加权的指数和。事实上等距实插值解在 \(x\ge0\) 处的指数和为
\(e^{-tx}\Pr(Y_t>x)\)，其中 \(Y_t\) 是速率为各插值节点减去 \(t\) 的独立指数变量的和，由[留数公式](gamma_bernoulli_dilation_zh.md)得到。可把等距节点只放在 \([N/5,N/3]\)，于是各速率均 \(\gg N\)。因 \(g(x)\ll x\)，所求上界来自 \(\mathbb E Y_t^2=O(k^2/N^2)\)。整数取整后的误差是 \(O(N)\) 个连续 \(k\) 阶差分，各系数至多 \(1/2\)，故其绝对积分至多 \(O(N2^k(k+1)!/A^{k+2})\)。

令 \(T_3[n]=[3n]\)，取
\[
 w_0=[L]-\sum_{j=0}^{r-1}(T_3-1)Q_{3^j}.
\]
矩条件由望远镜求和得到，对数和为 \(\log L-r\log3=0\)。由前段 \(I(w_0)\ll(\log N)/N\)，高度为 \(e^{O(k)}\)。

## 指定调和项

记 \(y_0=\sum w_{0,n}f_n\)，则 \(y_0\in J^{-1}\mathbb Z\)，\(|\gamma-y_0|\le I(w_0)\)。对 \(y-y_0\) 用完整分母格的修正，得到
\[
 I(w)\le I(w_0)+2|y-y_0|+e^{-k\log k+O(k)}
 \ll|\gamma-y|+(\log N)/N.
\]
即使假设 \(\gamma=y\) 有理，绝对积分仍有固定量级的损失。这一构造没有控制有符号积分是否严格非零。
