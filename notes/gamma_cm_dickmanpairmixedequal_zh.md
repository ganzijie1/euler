# 两次整数优化的精确相等判据

固定 \(0<p<q\) 为整数，取 \(M=17a\)。只涉及整数和有理数的测试如下。在[三尺度记号](gamma_cm_dickmanpairmixedgrid_zh.md)中令 \(F_a(T,U;j)\) 为满足
\[
 S_1+S_2+S_3=T,\qquad S_2+2S_3=0,\qquad
 \sum_{i,d} w_{id} A_d(b_i)=U
\]
的整数权重中
\[
 \max\left(\max_{i,d}|w_{id}|,\ |w_{1,a}|+j\right)
\]
的最小值。取 \(j\) 为 0 或 \(\lfloor\sqrt a/2\rfloor\)。

若 \(\gamma=p/q\)，则对每个充分大的 \(a\)，两个 \(j\) 中至少有一个满足
\[
 F_a(q-p,0;j)=F_a(p,-p;j).
\]
若 \(\gamma\ne p/q\)，则对所有充分大的 \(a\) 两种相等都不成立。因此只要证明对每个 \(p,q\) 无穷多次两种相等同时失败，就可证明无理性。

## 两个相位

对固定 \(T,U\in\mathbb Z\) 且 \(T\gamma+U\ne0\)，令 \(S_a\) 为[全部正积分之和](gamma_cm_dickmanpairmixedadditive_zh.md)，\(e_a=E_a(1)\)，置
\[
 R_j=(|T\gamma+U|+j e_a)/S_a.
\]
正性给出 \(F_a\ge\lceil R_j\rceil\)。按[固定前段的舍入](gamma_cm_dickmanpairmixedround_zh.md)，总有 \(F_a\le\lceil R_j\rceil+1\)，并且当 \(\lceil R_j\rceil-R_j\ge1/8\) 时最终达到下界。具体地，将第一尺度的总目标改为 \(T\)，前段的符号为 \(\operatorname{sgn}(T\gamma+U)\)，前段第一项幅度取 \(H-j\)，其余项仍为 \(H\)。尾段所需误差随之变为带符号的 \(H T_n-(H-R_j)S_a\)。前段仍是整数，局部格条件照旧，整数修正只在尾段进行。

对于两组给定的 \(T,U\)，其 \(|T\gamma+U|\) 分别为 \((q-p)\gamma,p(1-\gamma)\)，都严格为正。二者相等恰当 \(\gamma=p/q\)。这时两组的 \(R_j\) 完全相同。又由[单项和总量的渐近式](gamma_cm_dickmanpairmixedconstant_zh.md)有
\[
 \lfloor\sqrt a/2\rfloor e_a/S_a\to1/2 .
\]
所以两种 \(j\) 所给的 \(R_j\) 不可能同时与其上取整相差小于 \(1/8\)。至少一个相位两组都取到相同的下界。

若二者不等，则两个 \(R_j\) 的差为 \((q\gamma-p)/S_a\)，绝对值趋于无穷。整数舍入误差有界，故最终不会相等。

该测试没有给出关于 \(p,q\) 的统一起点，不能把某次有限检验的失败直接用作排除有理候选的证书。
