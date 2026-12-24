# 固定对数系数后，最小正积分的两个可能范围

令 \(T_N=N\log\log N/\log N,\ c_*=2\log((1+\sqrt5)/2)\)。固定 \(0<\rho<c_*\)，置
\[
 d_N=\prod_{p\le \rho T_N}p,\qquad Q_N=2^{\lfloor T_N\rfloor}.
\]
取所有在开正方形内严格为正、双次数至多 \(N\) 的整系数分子，要求其质量 \(C\) 为正整数，素数对数系数只有 \(Q_N/d_N\) 乘 \(\log2\)，有理项为 \(-a/d_N\)，其中 \(a\) 为整数。令 \(J_N\) 是这些分子的最小积分。下述结论依赖 [OpenAI 曲线周期子空间定理](https://github.com/openai/math/blob/2c4c41bc28c6b9ea621a8ca587988cfff55c269c/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean#L172-L184)。

* 若 \(\gamma\) 有理，\(-\log J_N/T_N\to\rho\)。
* 若 \(\gamma\) 无理，\(\limsup(-\log J_N/T_N)\ge c_*\)。更强地，任取 \(\rho<\sigma<c_*\) 和 \(1<A<c_*/\sigma\)，存在无穷多个 \(n\)，使整个整数区间 \([n,An]\) 上都有 \(J_N\le e^{-\sigma T_N}\)。

这里没有预设质量上界。对固定 \(N\)，积分有界的正分子只有有限多个，因为绝对积分控制每个系数，见[绝对积分下界](gamma_sondow_absolute_zh.md)。下面的构造保证集合从某处起非空。

## 有理情形的上下界

取 \(\rho<\epsilon<c_*\)，使用 [Jacobi 构造](gamma_sondow_jacobimass_zh.md)及[分数对数系数](gamma_sondow_fractionallog_zh.md)，得到初始积分
\[
 0<I_0=B_h\gamma+Q_N\log 2/d_N-R_N\le e^{-(\epsilon+o(1))T_N},
 \quad D_NR_N\in\mathbb Z .
\]
设 \(\gamma=u/v\) 为最简分数。对充分大的 \(N\)，有 \(v\mid B_h\)。因为 \(d_N\) 无平方因子，不能预设 \(v\mid d_N\)。为处理任意质量，记 \(v_N=v/\gcd(v,d_N)\)。所有可能正积分都至少为
\[
 \frac{\{v_N Q_N\log 2\}}{v_N d_N}.
\]
这是由于乘以 \(v_Nd_N\) 后，质量项和有理项都成为整数。由[二进判据的子空间估计](gamma_sondow_binarycriterion_zh.md)，对任何固定正整数 \(w\) 有 \(\|wQ_N\log2\|_{\mathbb R/\mathbb Z}\ge e^{-o(T_N)}\)，且 \(v_N\) 仅取有限个值。这给出所需下界。

又可令目标积分为 \(\{Q_N\log2\}/d_N\)，它至少为 \(e^{-(\rho+o(1))T_N}\)，远大于 \(I_0\)，两者之差在 \(D_N^{-1}\mathbb Z\) 中。由[对角正修正](gamma_sondow_diagonalsmall_zh.md)达到此目标，得到匹配的上界。当 \(v\mid d_N\) 时，最小值即为该目标。若希望对任意固定 \(v\) 最终均取等号，可统一改用
\[
 d_N=\operatorname{lcm}\left(\prod_{p\le\rho T_N}p,\ D_{\lfloor\sqrt N\rfloor}\right).
\]
其对数仍为 \((\rho+o(1))T_N\)，素数幂仍满足整数提升条件，且最终被每个固定整数整除。

## 无理情形的整段上界

取 \(A\sigma<\epsilon<c_*\) 和 \(0<\alpha<c_*-\epsilon\)。在次数 \(n\) 上用 Jacobi 版本的[放大后舍入](gamma_sondow_uniformmass_zh.md)。若 \(\gamma\) 无理，则对无穷多个 \(n\) 有既约 \(p/r\) 满足
\[
 r\ge 1/V_n,\quad
 \max_{1\le l\le r}|l B_{h(n)}\gamma-lp/r|=o(V_n),\qquad
 V_n=e^{-(\epsilon+o(1))T_n}.
\]
其中 \(V_n\) 取所有 \(l\) 的共同正积分上界，可将它略放大以保证上述渐近式。

对 \(n\le N\le An\) 各自加入次数至多 \(N\) 的对数积分 \(Q_N\log2/d_N-A_N\)，代价 \(o(V_n)\)。用网格 \(lp/r+A_N\bmod 1\) 选取 \(l\)，使其小数部分在 \([4V_n,5V_n]\)。与[二进判据](gamma_sondow_binarycriterion_zh.md)一样，补上非负对角项使有理项为整数。积分至多 \(6V_n\)，因 \(T_N\le(A+o(1))T_n\)，得到整段结论。质量始终允许使用次数 \(n\) 的 \(l B_{h(n)}\)。

无理性证明仍需要一个独立理由来排除第一种增长率。
