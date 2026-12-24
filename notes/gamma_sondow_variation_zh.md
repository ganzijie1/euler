# 权重总量和高阶差分的下界

沿用[零余数尾和](gamma_sondow_zerotail_zh.md)的整数权重、固定窗口及 \(R\in\mathbb Z\)，设 \(B\ne0\)，\(A=\sum_j|b_j|\le J^D\)，\(D\) 固定。无需乘积条件。采用 [Runbo Li 的预印本 v6](https://arxiv.org/abs/2407.05651v6) 所述几乎所有短区间素数存在性，取 \(\theta=2/43\)。用贾朝华的结果可取 \(\theta=1/20\)。

对任意固定 \(\epsilon>0\) 和非负整数 \(d\)，有
\[
 A\gg J^{1-\theta-\epsilon}\min(J,|B|),\qquad
 \#\{j:\Delta^d b_j\ne0\}\gg J^{1-\theta-\epsilon}.
\]
这里区间外补零，\(\Delta\) 表示前向差分。隐常数可依赖窗口、\(D,d,\epsilon\)。特别地，即使在稠密支撑上，分段常数或固定次数分段多项式也需要很多分段。

## 总量

只需考虑小的 \(\epsilon\)。取 \(y=\lceil J^{\theta+\epsilon/3}\rceil\)，整数 \(L>8(C+1)/c\)，\(M=\operatorname{lcm}(1,\ldots,L)\)。用前文记号
\[
 u_r=6\sum_{j\ge r}b_j-b_r+b_{r-1},\qquad
 F(x)=\sum_{a\le L}(M/a)u_{ax}.
\]
于是 \(\sup |F|\ll A,\ \sum_{x\ge1}|\Delta F(x)|\ll A\)，后者由各等差子列上的总变差至多为原序列总变差得到。对 \(r\in[cJ/2,3cJ/4]\) 有
\[
 6MB=\sum_{k\le L}\frac{\mu(k)}k F(kr).
\]
除 \(o(J)\) 个整数 \(r\) 外，每个 \([kr,kr+y]\) 内都可选素数 \(p_k\)。由 \(R=\sum u_r/r\in\mathbb Z\) 知 \(a_k=F(p_k)/p_k\in\mathbb Z\)，且 \(|a_k|\ll A/J\)。从而
\[
 \left|6MB-r\sum_{k\le L}\mu(k)a_k\right|
 \ll yA/J+\sum_{k\le L}\sum_{x=kr}^{kr+y}|\Delta F(x)|.
\]
右边对所有可用 \(r\) 求和为 \(O(yA)\)。故至少正比例的 \(r\) 使左边不超过 \(T=K y A/J\)，其中 \(K\) 为适当常数。

若 \(T\ge6M|B|\) 即得第一式。否则这批 \(r\) 均整除某个非零整数 \(6MB+h\)，\(|h|\le T\)。各整数大小至多 \(O(J^D)\)，由初等约数界，全部可能的 \(r\) 至多 \((2T+1)J^{o(1)}\) 个。故 \(T\ge J^{1-o(1)}\)，也得到第一式。

## 差分

假定 \(\Delta^d b\) 的支撑大小小于 \(J^{1-\theta-\epsilon}\)。对固定整数 \(N>D+d+4\)，除 \(o(J)\) 个上述 \(r\) 外，每个 \(k\le L\) 的区间 \([kr,kr+Ny]\) 内至少有 \(N\) 个不同素数。可对 \(N\) 个长度 \(y\) 的左开右闭子区间分别应用短区间定理，必要时将起点右移一格并缩短一半。

再排除使某个 \([akr-2,akr+aNy+d+2]\) 遇到差分支撑的 \(r\)，其中 \(a,k\le L\)。排除个数为 \(O(yJ^{1-\theta-\epsilon})=o(J)\)。对保留的 \(r\)，在这些区间内 \(b\) 由次数小于 \(d\) 的多项式给出，\(d=0\) 时恒零。故 \(F(x)\) 在每个 \([kr,kr+Ny]\) 上等于次数至多 \(d\) 的多项式 \(P_k(x)\)。

由起始 \(d+1\) 点的牛顿插值，\(d!P_k\in\mathbb Z[X]\)，且 \(|d!P_k(0)|\ll AJ^d\)。区间内每个素数 \(p\) 都整除 \(d!P_k(p)\)，故整除 \(d!P_k(0)\)。素数乘积远大于该上界，得到 \(P_k(0)=0\)。

最后对 \(x=r,\ldots,r+d\) 作同一有限反演，得到多项式恒等式
\[
 6MB=\sum_{k\le L}\frac{\mu(k)}k P_k(kX).
\]
取 \(X=0\) 即矛盾。

两条限制同样适用于 \(t=0\)。当 \(B\) 固定而高度允许达到 \(O(J)\) 时，仍有空间容纳总量达到 \(O(J^2)\) 且频繁变动的权重，故尚不能排除有理假设。

## 引入黎曼猜想后的对数界

单列 RH 输入，见 [Alpöge–Claude 证明的介绍](https://arxiv.org/abs/2612.09198) 以及 [Selberg 均方界的显式版本](https://arxiv.org/abs/2206.00433)。在 RH 下可将两处 \(J^{1-\theta-\epsilon}\) 都换为 \(J/\log^2 J\)。

事实上取整数 \(y=\lceil K_0\log^2 J\rceil\)，由
\[
 \int_X^{2X}|\psi(x+y)-\psi(x)-y|^2\,dx\ll Xy\log^2 X
\]
可知起点 \(x\asymp J\) 中无素数的例外个数为 \(O(J/K_0)+o(J)\)。这里 \(\psi\) 为第二切比雪夫函数，整数长度时在各单位半开区间内增量恒定。含高次素数幂的区间至多 \(O(y\sqrt J\log J)\) 个。取 \(K_0\) 足够大，即可对有限多个要求同时保留正比例的起点。差分证明只需假设支撑小于 \(\eta J/y\)，\(\eta\) 足够小。

总量证明要消除约数界的损失。记 \(n=6M|B|\)，若 \(A\ge J^2/y\) 已满足要求。否则 \(n=o(J^2)\)。在 \(T<n\) 时，正比例的 \(r\asymp J\) 满足 \(|n-mr|\le T\)，其中 \(m\) 为正整数。若 \(T\ge n/2\) 已足够。否则 \(m\asymp n/J\)，每个 \(m\) 允许至多 \(1+2T/m\) 个整数 \(r\)，合计为 \(O(n/J+T)\)。因此 \(T\gg J\)，证毕。这个计数也允许前面总量证明去掉 \(A\le J^D\) 的要求。

## 跨尺度的限制

设 \(H=o(J/\log^2 J)\)，则由 \(A\ll JH\) 得 \(|B|\ll H\log^2 J=o(J)\)。加上乘积为 \(2^t\) 且 \(|t|\ll\log J\) 的条件。在两个尺度 \(J_1=J\le J_2=Q\) 上，各取一组满足相同渐近高度限制且 \(B_i\ne0\) 的权重。由积分上界，
\[
 |6B_i\gamma+3t_i\log2-R_i|\ll J_i^{-2},
 \qquad (J_1,J_2)=(J,Q).
\]
若两组的 \(t_i=0\)，则对任意固定 \(0<\delta<1\)，在 \(Q\le J^{2-\delta}\) 时，整数 \(B_1R_2-B_2R_1\) 的绝对值为 \(O(QJ^{-2})=o(1)\)，故三元组共线。

一般情形加强假设为 \(H_i\ll J_i^\alpha\)，其中 \(0<\alpha<1\) 固定。此时 \(|B_i|\ll J_i^\alpha\log^2 J_i\)，积分误差为 \(O(J_i^{\alpha-3})\)。取固定 \(1<\rho<(3-\alpha)/(2\alpha)\)，假设 \(Q\le J^\rho\)。若 \(x=B_1t_2-B_2t_1\ne0\)，则
\[
 |x|\ll Q^\alpha\log^3 Q,\qquad
 \|3x\log2\|\ll Q^\alpha(\log^2 Q)J^{\alpha-3}.
\]
因 \(2\rho\alpha<3-\alpha\)，这与[曲线周期子空间定理给出的下界](gamma_sondow_logwindow_zh.md)矛盾。故两方向共线。消去对数与欧拉常数后，整数 \(B_1R_2-B_2R_1\) 的绝对值为 \(O(Q^\alpha(\log^2 Q)J^{\alpha-3})=o(1)\)，故三元组也共线。

因此若每个充分大的二进尺度都有满足加强假设的权重，则相邻尺度强迫 \(t/B,R/B\) 都固定，取极限得到 \(6\gamma+3(t/B)\log 2=R/B\)。在全程 \(t=0\) 的情形，仅原高度假设就会推出 \(\gamma\) 有理。现有一次高度构造未达到这里的小高度假设。
