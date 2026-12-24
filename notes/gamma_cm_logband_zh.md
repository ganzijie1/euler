# 权重代价的显式下界

沿用[抵消倍数](gamma_cm_logcost_zh.md)记号，对任意 \(\delta\to0^+\) 的正核序列有
\[
 \liminf\delta\log K\ge\pi^2.
\]

取子列使 \(\delta\log K\to L<\infty\)。前文给出
\[
 L+o(1)\gg\min(\sqrt{\delta B},B/m).
\]
由于 \(B/m\to\infty\)，可再取子列使 \(\delta B\to b\in[1,\infty)\)，且 \(\delta m\to0\)。

## 极限概率分布

取 \(Y=(T-1)/\delta\)。则 \(\mathbb E Y=-1/(\delta B)\)，且
\[
 \mathbb E[\phi(T)/\delta^2]=1/(\delta B),\qquad
 \phi(t)=(t-1)\log t .
\]
由 \(\phi(t)\gg\min((t-1)^2,|t-1|)\)，有
\(\mathbb E[|Y|\mathbf1_{|Y|>R}]\ll 1/R+\delta\) 对 \(R\ge1\) 成立。故可取弱收敛子列，极限变量 \(Y_0\) 的均值为 \(-1/b\)。在有界区间上 \(\phi(1+\delta y)/\delta^2\to y^2\) 一致，截断给出 \(\mathbb E Y_0^2\le1/b\)。因此
\[
 \operatorname{Var}Y_0\le(b-1)/b^2\le1/4.
\]
\((\log T)/\delta\) 有同一弱极限。

对固定 \(s\ne0\)，Gamma 乘积的 Riemann 和给出
\[
 \delta\log\frac{\Gamma(m)}{|\Gamma(m+is/\delta)|}
 \to \frac12\int_0^\infty\log(1+s^2/x^2)dx=\pi|s|/2.
\]
被积函数递减可积，\(\delta m\to0\)，积分值用分部积分得到。故由前文 Mellin 估计，极限特征函数在 \(|s|>2L/\pi\) 为零。

## 特征函数支撑与方差

若中心化实变量的特征函数 \(F\) 在 \([-W,W]\) 外为零，则方差至少为 \(\pi^2/W^2\)。确实，取步长 \(h>0\)，\(n=\lfloor W/h\rfloor\)。序列 \(F(kh)\) 是单位圆概率测度的 Fourier 系数，故其有限 Fourier 和为非负三角多项式。可写成 \(|\sum_{j=0}^n a_j e^{ij\theta}|^2\)，这是将互为倒数共轭的根配对、单位圆上偶重根取一半得到的分解。因此 \(\sum|a_j|^2=1\)，且
\[
 \Re F(h)=\Re\sum_{j<n}a_{j+1}\overline{a_j}
 \le\cos(\pi/(n+2)).
\]
右端是相邻两条副对角线上为 \(1/2\) 的对称矩阵的最大特征值，由离散正弦基直接对角化。令 \(h\to0\)，比较二阶项得证。

应用于 \(W=2L/\pi\) 得 \(L\ge\pi^2\)。整个推导只用归一化、正性和前文的矩等式。
