# 归一化共同值在放宽范数后的存在性

令 X 趋于无穷。存在整系数 P 无常数项，质量一，对数和零，次数 \(X^{O(1)}\)，使所有 \(X\le q\le 2X\) 的素数满足
\[
 Z_q(P)=Y,\qquad
 |Y-\gamma|\le e^{-12X},\qquad
 \log\operatorname{den}(Y)=O(X^3/\log X),\qquad
 \log(1+\|P\|)=O(X/(\log X)^2).
\]
这里 Y 是单个有理数。由[范数下界](gamma_cm_harmoniccheb_zh.md)，所列范数的对数在常数倍内最优。分母对数仍远大于无理性判据所需的保证范围。

## 各素数的调节列

以[插值构造](gamma_cm_harmoniccheb_zh.md)中 \(\lambda=14\) 的 P 为起点。取 \(J=\lceil X^{30}\rceil\)，令
\[
 U_{q,h}=(1-F_q)x^J(1-x)^h,\quad
 d_q(h)=h-2+v_q((h-1)!).
\]
质量与对数和为零。由[Newton 差分](gamma_cm_harmonicfirst_zh.md)，对任意区间素数 r 有
\[
 v_r(Z_r(U_{q,h}))\ge d_r(h).
\]
当 \(r=q,\ (q-1)\mid h\) 时等号成立。事实上第 h 阶二项式矩为 \((-1)^h(1-q^h)\)，模 q 非零，而 \(\sum_{a=1}^{q-1}a^{-h}\) 为单位。更高阶项赋值严格增加。\(L_q F_q\) 的部分没有 \(1/q\) 放大，不能抵消首项。

设 \(t_0=\lceil 100X^2/\log X\rceil\)，令 \(t=t_0+4l\lceil X\rceil,\ l=0,1,\ldots\)。在每层为各 q 取 \(h_q(t)\) 为不小于 t 的最小 \(q-1\) 的倍数。写 \(f_q(t)=d_q(h_q(t))\)。只取至 \(t\) 首次超过 \(2X^7\)。假定目标 Y 与起点在 q 处模 \(q^{f_q(t_0)}\) 相同。

在 t 层开始时已达到 \(f_q(t)\) 的精度。用 \(U_{q,h_q(t)}\) 的整数倍可达到下一层精度 \(f_q(t')\)，只需指定系数模 \(q^{f_q(t')-f_q(t)}\)。为避免影响其他 r，另要求该系数模 \(r^{f_r(t')-d_r(t)}\) 为零。所有指数至多 \(7X\) 对充分大的 X 成立，因为阶乘赋值在长度至多 \(6X+4\) 的段上增加 \(O(1)\)，这用到了下标为 \(O(X^7)\)。中国剩余定理给出绝对值至多 \(\exp(8X^2)\) 的系数。

另一方面
\[
 \|U_{q,h}\|\ll \mathrm B(J,h+1)\le(h/J)^h .
\]
由 h 的上下界，所有修正项合计范数小于 \(e^{-100X^2}\)。由于每项质量与对数和均为零，实数端各坐标的改变也同阶。最后达到了[实数修正](gamma_cm_harmonicrealstep_zh.md)所要求的局部精度。

## 选择有理数

置 \(M=\prod_q q^{f_q(t_0)}\)，则 \(\log M=O(X^3/\log X)\)。选一个由 \((2X,X^4]\) 内不同素数组成的乘积 D，使 \(Me^{13X}\le D\le X^4Me^{13X}\)，由素数定理可行。选整数 u 满足所有
\[
 u\equiv D Z_q(P)\pmod{q^{f_q(t_0)}}
\]
并使 \(|u-D\gamma|\le M/2\)。这些剩余类合法，因为每个 \(Z_q\) 在 q 处为整。取 \(Y=u/D\)，先完成以上各层调节，再做[实数修正](gamma_cm_harmonicrealstep_zh.md)及[精确修正](gamma_cm_harmonicexactlift_zh.md)，得到所述等式。

选择 u 时已经使用 \(\gamma\) 的实数位置，不能从这一步得到优于网格间距的有理逼近。

[局部核验](verify_gamma_harmonicexactcommon.py)检查二十组差分赋值和若干小素数处的极点分离。这些有限检查不验证整个存在性论证。
