# 旋转判据的区间条件与频率

将[旋转判据](gamma_rotated_carry_zh.md)中 \(b=1\) 时的 \(C\) 换成 \(C+(\gamma-\alpha)e^i\)，取 \(1/2<\alpha<1\)。于是原计算在 \(\alpha=\gamma\) 处恢复。沿用[密度笔记](gamma_rotated_density_zh.md)中的 \(F_n\)。设
\[
 r_n=\Re(i^{-n-1}R_n),\qquad s_n=\Re(i^{-n-1}S_n).
\]
有 \(r_n=1/(n+1)+O(n^{-3}),\ s_n=1/(n+1)^2+O(n^{-4})\)。对充分大的 \(n\)，条件 \(\Re a_n=1\) 等价于
\[
 \alpha(F_n+r_n)-s_n \pmod1\in
 \left[\frac{1/2-r_n}{n+1},\frac{3/2-r_n}{n+1}\right].
\]
端点相等时需按最近整数规则取舍。事实上 \(\Re(i^{-n-1}x_n)\) 是 \(s_n-\alpha(F_n+r_n)\) 的居中余数，而 \(\Re a_n\) 是 \(r_n-(n+1)\Re(i^{-n-1}x_n)\) 的最近整数，因为余下项是 \(x_{n+1}\) 的一个带符号分量。注意 \(F_n+r_n=n!\Re(i^{-n-1}e^i)\)，故频率绝对值介于 \(c n!\) 与 \(n!\) 之间。

在 \((1/2,1)\) 的归一化 Lebesgue 测度下，记上述事件为 \(E_n\)，则
\[
 \Pr(E_n)=1/(n+1)+O(1/n!),\quad
 \sum_{m<n\le X}|\Pr(E_m\cap E_n)-\Pr(E_m)\Pr(E_n)|=O(\log X)
\]
其中后一个求和可以遍历所有不超过给定上限的有序对。因为 \(E_m\) 是 \(O(m!)\) 个区间的并，每段上用周期 \(1/|F_n+r_n|\) 计数，仅两端的残段给出 \(O(1/n!)\) 的误差。逐 \(n\) 求和时 \(\sum_{m<n} m!/n!=O(1/n)\)。

于是 \(N_X=\sum_{n\le X}1_{E_n}\) 的均值为 \(\log X+O(1)\)，方差为 \(O(\log X)\)。在 \(X_j=\lfloor e^{j^2}\rfloor\) 上用 Chebyshev 不等式和 Borel–Cantelli 引理，再由单调性填满各段，得到对几乎所有 \(\alpha\) 有
\[
 N_X(\alpha)\sim\log X .
\]
该论证不能直接应用到指定的 \(\gamma\)。在[有限样本](verify_gamma_rotated_carry.py)中，\(0\le n<800\) 满足实部条件的下标为 \(0,1,20,24,90,139,403,612,699\)。
