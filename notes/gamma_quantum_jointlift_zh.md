# 同时控制平方同余和实数误差

沿用[平方同余](gamma_quantum_liftcost_zh.md)，取原始阶梯，\(M=M_j\)。在同一六项区间上取非零整二次型
\[
 P=ux^2+vxy+wxz+s yz,\qquad
 P(X_i)\equiv T b_i^2\bmod M_i^2
\]
其中 T 是可变的公共整数。定义
\[
 \Delta(P)=w+v/e-2fu,\quad
 P_0(y,z)=P(-gy-\gamma z,y,z).
\]
对固定 \(1/2<\sigma<1\)，在高度不超过 \(M^\sigma\) 时，
\[
 \min |\Delta(P)|=M^{2-3\sigma+o(1)} .
\]

## 下界

[平方同余下界](gamma_quantum_liftcost_zh.md)给出
\(v-2uT_j,\ s-wT_j-C_j(v-2uT_j)\)
乘一个多项式大小的正整数后都被 M 整除。再乘 \(\operatorname{lcm}(1,\ldots,j)\)，两组同余都化成[四列插值](gamma_quantum_four_zh.md)的条件，其中 \(N=j,\ a=0\)，输入是 \((2u,v,w,s)\) 乘公因子。因 \(j!=M^{1+o(1)}\)，把高度指数略增再取极限即得下界。

## 上界

取 \(B=\operatorname{lcm}_{i=j}^{j+5}M_i,\ T_*=T_{j+5}\)。要求
\[
 v\equiv 2uT_*,\quad s\equiv wT_*\pmod B.
\]
格的余体积为 \(B^2\)。对固定 \(1/2<\tau<\sigma\)，令 \(H=M^\tau\)，由对称凸体定理得到非零整数解，\(|u|,|v|,|s|\le H\)，且 \(|\Delta(P)|\le 2B^2/H^3\)，于是 \(|w|=O(H)\)。把 P 及 \(T=uT_*^2-vT_*\) 同乘 \(\operatorname{lcm}(1,\ldots,j+5)^2\)，代入整格即满足平方同余。此因子为 \(M^{o(1)}\)。令 \(\tau\) 趋于 \(\sigma\) 即得上界。

## 对实际误差的结论

在 \(\sigma<2/3\) 时，所有这类二次型在六项上的最大误差都远大于 \(M^2\)。在 \(\sigma>2/3\) 时存在二次型使最大误差比 \(M^2\) 小任意固定多项式因子。临界指数等于 \(2/3\) 的情形仍待分析。

事实上置 \(l=x+gy+\gamma z\)，有恒等式
\[
 P-P_0=l\left[ul+(v-2ug)(y-z/e)+\Delta(P)z\right].
\]
在 \(X_i\) 上，\(l\) 与 \(y-z/e\) 的绝对值均为 \(M^{o(1)}\) 以内，且 \(|z|=M^{2+o(1)}\)。在前三项中至少一项满足 \(|l|\ge M^{-o(1)}\)，因为由[三项恢复](gamma_quantum_single_zh.md)可在至多多项式损失下恢复 \(\ell H_j\)，其范数至少为 \(M^{-o(1)}\)。当 \(\sigma<2/3\) 时方括号中末项主导，故最大误差至少为 \(M^{4-3\sigma-o(1)}\)。当 \(\sigma>2/3\) 时取上界构造，最大误差至多为 \(M^{\max(\sigma,4-3\sigma)+o(1)}\)。

这个实数修正允许出现 \(y^2,yz,z^2\) 三项，系数随 j 变化。[固定参数的平方判据](gamma_quantum_squarelift_zh.md)需要一个固定的 \(t y^2\)。两者间尚缺少控制另外两项和参数变化的论证。
