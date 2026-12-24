# 节点上限的显式常数

在[全部阶数的下界](gamma_cm_logoptimal_zh.md)中，有
\[
 \liminf N\delta\ge 2\pi\sqrt{e-1}.
\]
仍令 \(B-A=1\)，只考虑 \(N\delta\) 有界的序列。内区间密度估计给出 \(B/N^2\ll\delta\)，故 \(\delta B\) 有界。照[频带论证](gamma_cm_logband_zh.md)取子列得 \(\delta B\to b,\ \delta m\to0,\ N\delta\to D\)，且 \(Y=(T-1)/\delta\) 弱收敛到方差至多 \(1/4\) 的 \(Y_0\)。

记 \(X=(1+\cos\theta)/2,\ t=-\log X\)，在正半周上取 \(\theta(t)\)，\(\theta_0=\theta(1)\)，故 \(\theta'(1)=1/\sqrt{e-1}\)。令 \(R(X)\) 为 \((1-X)\) 乘上函数 \(-\log X/(1-X)\) 在 \(e^{-1}\) 处的切线。该函数由积分 \(\int_0^1(1-u+uX)^{-1}du\) 看出是递减凸函数，切线在 1 处值为 \((3-e)/(1-e^{-1})>0\)。故 \(0\le R\le t\)，在 \(t=1\) 处误差二阶消失。

考虑三角多项式
\[
 \frac{P(X)R(X)^{m-1}}{B m!}\cdot
 \frac{\sin^2\theta}{2\sin\theta_0}
 \left(\frac{1+\cos(\theta-\theta_0)}2\right)^{\lfloor\sqrt N\rfloor}.
\]
它的次数至多 \(N+2m+2+\sqrt N\)。在正半周相对原概率密度的比值一致有界，在 \(T=1+O(\delta)\) 上趋于 1。负半周上由于最后一项，相对镜像密度的比值一致趋零。因此对固定 \(s>D\)，取 \(k=\lceil s/\delta\rceil\)，乘以 \(e^{ik(\theta-\theta_0)}\) 后整周积分的极限为 \(\mathbb E\exp(is\theta'(1)Y_0)\)。而 \(k\) 最终超过次数，故积分为零。由共轭对称，\(\theta'(1)Y_0\) 的特征函数支撑在 \([-D,D]\)。应用频带方差下界即得结论。
