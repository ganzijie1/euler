# 四倍以上区间内的最小权重与欧拉常数

固定 \(\lambda>4,\ M=\lceil\lambda a\rceil\)。沿用[精确代价](gamma_cm_dickmanpairmixedcost_zh.md)的三个整数方程和最小权重高度 \(H_a(\rho)\)。则对任意固定有理数 \(\rho\)，
\[
 \lim_{a\to\infty}a^{3/4}e^{-2\sqrt a}H_a(\rho)
 =\sqrt{e/\pi}\,|\gamma-\rho|.
\]
更强地，对任意固定 \(C>0\) 和所有满足 \(|\rho|\le C,\ M!\rho\in\mathbb Z\) 的目标，有一致估计
\[
 \frac{|\gamma-\rho|}{S_a}\le H_a(\rho)
 \le (1+o(1))\frac{|\gamma-\rho|}{S_a}+O_C(a^4),
 \qquad S_a=\sum_{i=1}^3\sum_{d=a}^M E_d(b_i).
\]
本式 \(b_i=1,2,4\)。\(S_a\) 仅在本页表示误差之和。

## 正积分的总量

[积分拆分](gamma_cm_dickmanpairmixedsplit_zh.md)给出
\[
 E_d(b)=e^{-b}R_d(b)+B_d(b),\qquad
 R_d(b)=b\int_0^\infty e^{-bu}\left(\frac{u}{1+u}\right)^d du,\qquad
 0<B_d(b)\le b^{d+1}/(d+1)! .
\]
第二式由一次分部积分得到。对所有 \(d\ge a\) 作几何求和得
\[
 \sum_{d\ge a} R_d(b)=b\int_0^\infty(1+u)e^{-bu}\left(\frac{u}{1+u}\right)^a du
 \sim\sqrt{\pi}e^{b/2}b^{-1/4}a^{3/4}e^{-2\sqrt{ab}}.
\]
具体地令 \(u=\sqrt{a/b}\,v\)，在 \(v\) 的固定正紧区间内，指数为
\[
 -\sqrt{ab}(v+1/v)+b/(2v^2)+O_b(a^{-1/2}).
\]
唯一极小点 \(v=1\) 处 \(v+1/v\) 的二阶导数为 2。小端 \(v<1/4\) 用 \(\log(1+1/u)\ge1/(u+1)\) 截断，大端 \(v>4\) 用 \(e^{-bu}\) 截断，中段可直接用 Laplace 法。由同样计算少掉因子 \(1+u\) 后
\[
 R_d(b)\sim\sqrt\pi e^{b/2}b^{1/4}d^{1/4}e^{-2\sqrt{bd}}.
\]
因此 \(S_a\sim\sqrt{\pi/e}\,a^{3/4}e^{-2\sqrt a}\)，而且对于任一固定 \(1<\tau<\lambda\)，仅保留第一尺度上 \(a+3\le d\le\lfloor\tau a\rfloor\) 的 \(e^{-1}R_d(1)\) 就有相同等价量。整数方程给出 \(\gamma-\rho=\sum w_{id}E_d(b_i)\)，由正性立即得下界。

## 先选整数投影

选充分小的固定 \(\epsilon>0\) 使 \(4+\epsilon<\lambda\)，可在上端 \(M_0=\lceil(4+\epsilon)a\rceil\) 先作[四行舍入](gamma_cm_dickmanpairmixedfourcut_zh.md)，实际起点 \(a'=\lceil(1+\epsilon/20)a\rceil\)。上端调节至 \(M\) 留给最后修正。选实目标
\[
 z=0,\quad Y_1=\alpha_1+e(\gamma-\rho),\quad Y_2=Y_3=0 .
\]
于是得到有整数权重表示的投影 \((X_i,Y_i)\)，坐标与目标之差 \(\le\exp(-c a\log a)\)，并且
\[
 \sum_i e^{-b_i}(Y_i-\alpha_{b_i}X_i)=\gamma-\rho+o(1/a!).
\]
对尺度 2 和 4 保持区间 \([a',M_0]\) 的核舍入，权重为 \(O(a)\)。

## 在第一尺度分散权重

记 \(V_d=V_d(1), R_d=R_d(1)\)，\(X=X_1\)，\(Z=Y_1-\alpha_1 X_1\)。取 \(I=\{a+3,\ldots,\lfloor 2a\rfloor\},\,m=3a\)。给 \(I\) 中每项相同实权重 \(h\)，给 \(m\) 权重 \(g\)，解
\[
 h\sum_I V_d+gV_m=X,\qquad h\sum_I R_d+gR_m=Z .
\]
由二项式展开 \(V_d\le d e^{2\sqrt d}\)，单取 \(j=\lfloor\sqrt d\rfloor\) 一项用 Stirling 公式得 \(V_d\ge e^{2\sqrt d-O(\log d)}\)。所以 \(\sum_I V_d/V_m\le e^{-c_1\sqrt a}\)。消去 \(g\) 后，
\[
 h=\frac{Z-X R_m/V_m}{\sum_I R_d-(R_m/V_m)\sum_I V_d},
 \qquad
 |h|\le(1+o(1))|\gamma-\rho|/S_a+o(1),
\]
其中分母等价于 \(e S_a\)，且 \(|g|\le e^{-c_1\sqrt a}|h|+O(1)\)。

第一尺度已有整数表示支持在 \([a',M_0]\subset[a+3,M_0]\)。把它与上述实表示之差按三项递推的核基展开，系数舍入到最近整数。故可保留同一投影，在 \([a+3,M_0]\) 上用整数权重，最大绝对值 \(H_0\le(1+o(1))|\gamma-\rho|/S_a+O(a)\)。

## 精确修正有理项

第一尺度的 \(B_d\) 项合计至多 \(O(H_0/(a+4)!)\)，另外两个尺度的相应和为 \(o(1/a!)\)。所以有理项 \(U_0\) 满足
\[
 |U_0+\rho|\le O(H_0/(a+4)!)+o(1/a!).
\]
用[完整网格修正](gamma_cm_dickmanpairmixedgrid_zh.md)从 \(d=a+1\) 开始，首步乘数为 \(O(H_0/a^4+1)\)，后续乘数与初始误差无关。每个位置受至多三项影响，权重总增量至多 \(O(H_0/a^3+a^4)\)。这就给出一致估计。

## 无理性的整数判据

对每个固定有理数 \(\rho\)，若 \(\gamma=\rho\) 则 \(H_a(\rho)=O(a^4)\)。否则最小高度等价于 \(\sqrt{e/\pi}\,|\gamma-\rho|\,a^{-3/4}e^{2\sqrt a}\)。于是只要对每个有理目标，能用整数方程本身证明高度在无穷多个起点超过 \(a^5\)，便可证明无理性。上述极限中的常数含有待判定的距离，尚未独立证明它非零。
