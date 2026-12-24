# 最大阶数时不可改变的局部首项

用[算术阈值](gamma_cm_harmonicthreshold_zh.md)的记号 \(p>\sqrt M\)，取整数权重 \(P=\sum w_jx^j\)，质量 B，对数和为零，调和数和 T 为整数，前 \(s=p-2\) 阶导数在 1 消失。则
\[
 \frac{T(F_pP)-T/p}{p^{p-2}}\equiv -B\pmod p .
\]
特别地，\(p\nmid B\) 时该局部值必非零。对任意正整数 b，还可将 P 替换为 \(F_bP\)，右端变为 \(-b^{p-1}B\)。

## 一般素数

记 \(C_k=\sum w_j\binom jk\)，\(C_1,\ldots,C_s=0\)。对任意素数 q，函数 \(h(j)=H_{qj}-H_j/q\) 满足
\[
 h(j+1)-h(j)=\sum_{r=1}^{q-1}\frac1{qj+r}.
\]
Newton 差分展开给出
\[
 L_q(P)=T(F_qP)-T/q
 =\sum_{k>s} C_k (-q)^{k-1}(k-1)!
 \sum_{r=1}^{q-1}\prod_{i=0}^{k-1}(qi+r)^{-1}.
\]
故 \(v_q(L_q(P))\ge s+v_q(s!)\)。这是对所有素数同时成立的下界，求和本身是有限的。除以前述首项因子 \((-q)^s s!\) 后，模 q 仅剩 \(C_{s+1}\sum_{r=1}^{q-1}r^{-s-1}\)。

## 在临界素数

由前文的对数和与 T 整数条件，\(\sum_{p\mid j}w_j\equiv0\bmod p\)。故 \(M_{p-1}=\sum w_j j^{p-1}\equiv B\bmod p\)。因较低正阶矩全为零，\(C_{p-1}=M_{p-1}/(p-1)!\equiv-B\bmod p\)。代入一般公式，并用 \((p-2)!\equiv1\bmod p\)，得到所列首项。再伸缩 b 倍只需将 \(M_{p-1}\) 乘以 \(b^{p-1}\)，因为低阶矩仍消失。

这说明固定次数 N 和最大消失阶时的局部值受到限制。[有限处可变性](gamma_cm_harmonicprecision_zh.md)允许端点导数变化，未固定此条件。由[全范围范数](gamma_cm_harmonicfull_zh.md)，若 \(T=B\gamma\)，则上述非零首项仍然允许实范数趋于零。
