# 反对称计数中的欧拉常数与负奇数处的导数

在[多起点计数](gamma_interval_joint_zh.md)中用有理多项式加权，得到
\[
 T(g)=\int_0^1 g(\{1/t\})\,dt=\int_0^1g(x)\psi'(1+x)\,dx .
\]
这里 \(\psi\) 为对数导数 \(\Gamma'/\Gamma\)。记 \(\Delta f=f(1)-f(0)\)。两次分部积分给出
\[
 T(g)=g(1)-\gamma\Delta g+\int_0^1g''(x)\log\Gamma(1+x)\,dx.
\]
若 \(g(1-x)=-g(x)\)，则 \(\Delta g'=0\)。由 Hurwitz ζ 函数公式得到
\[
 T(g)=g(1)-\gamma\Delta g+\int_0^1g''(x)\log x\,dx+
 \sum_{\substack{1\le l\le\deg g-1\\l\ {\rm odd}}}
 \frac{\Delta g^{(l+1)}}{l!}\big(\zeta'(-l)+H_l\zeta(-l)\big).
\]
确实，令 \(F_l(x)=(\zeta'(-l,x)+H_l\zeta(-l,x))/l!\)，有 \(F_0(x)=\log\Gamma(x)-\log\sqrt{2\pi}\)，并对 \(l\ge1\) 有 \(F_l'=F_{l-1}\)，且 \(F_l(0)=F_l(1)\) 取连续延拓值。由 \(\log\Gamma(1+x)=\log x+\log\Gamma(x)\) 对 \(g''\) 反复分部积分，偶数 \(l\) 的边界差为零。含 \(\log x\) 的积分是有理数。

取 \(g_m=x^m(1-x)^m(1-2x)\)，则
\[
 T(g_0)=2\gamma-1,\qquad T(g_1)=2+12\zeta'(-1).
\]
对 \(m\ge1\)，欧拉常数项消失，最高导数项为非零有理数乘 \(\zeta'(1-2m)\)。因此这些计数与 \(1,\gamma,\zeta'(-1),\zeta'(-3),\ldots\) 之间存在有理三角变换。特别地，对任何反对称多项式，通过逐项消除以上公式中的所有 ζ 导数系数，最后只可能剩下一次式。这个消元结论不依赖各个常数之间是否存在未知关系。

结合[对称计数](gamma_interval_zeta_zh.md)，得到所有有理多项式权重的完整线性展开。OpenAI 的奇数 ζ 值结果覆盖对称部分中的高阶项，对上述第一项 \(2\gamma-1\) 仍需额外论证。

[90 位数值积分](../check_gamma_interval_moments.py)将直接积分与展开式逐项比较。对称部分 \(1\le m\le10\)，反对称部分 \(0\le m\le10\)，共 21 例。最大数值差约为 \(8.53\cdot10^{-88}\)。这是普通多精度计算，未用区间包围。
