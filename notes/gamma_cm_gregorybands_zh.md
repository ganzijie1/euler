# 每个大素数区间的首个分母由一个幂矩给出

设 \(n=N-1,\ M_k=\sum_a c_a a^k\)。在[截断和](gamma_cm_gregorysmall_zh.md)中，对奇素数 \(p\) 和 \(1\le k<p-1\)，若
\[
 kp\le n<(k+1)(p-1),
\]
则
\[
 \boxed{p^{k+1}k\,k!\,S\equiv M_k\pmod p.}
\]

写 \(A=-\log(1-z)/z=A_0+z^{p-1}A(z^p)/p\)，\(A_0\) 在 \(p\) 处整。由于 \(n<p^2\)，展开 \(1/A\) 到截断位置，至多用 \(k\) 次第二项，除以下标至多再损失一次。能达到 \(k+1\) 次损失的下标须为 \(p\) 的倍数且不小于 \(k(p-1)\)，故只能取 \(kp\)。于是
\[
 p^{k+1}S\equiv\frac{(-1)^k}k[z^k]C(1-z)A(z)^{-k-1}.
\]
换元 \(w=-\log(1-z)\) 取形式留数，右边的系数为
\([w^k]\sum c_a e^{-aw}=(-1)^k M_k/k!\)。[精确核验](verify_gamma_cm_gregorybands.py)逐项检查了 24252 个单项式和截断参数组合。

## 对中心构造的限制

若 \(\log\sum|c_a|=o(N)\) 且下标至多 \(N\)，对任意固定 \(K\) 有
\[
 \log\operatorname{den}(S)\ \ge\
 N\sum_{\substack{k\le K\\M_k\ne0}}\frac1k-o_K(N).
\]
因为每个区间内丢失的素数对数和至多为 \(\log|M_k|=o_K(N)\)，而由素数定理，该区间所有素数对数和为 \(N/(k(k+1))+o_K(N)\)。

特别是 \(M_1\ne0\) 时，分母对数至少为 \((1-o(1))N\)，已经超过 \(N\log2\)。对[中心正例](gamma_cm_gregorycentral_zh.md)，\(M_1(B)=T-2k\sum h_j\) 为负，且 \(M_1(D)=-49\)，故此障碍独立于二进分母。

[并行构造](gamma_cm_gregoryparallel_zh.md)的两个候选满足 \(M_1(C_1)-M_1(C_0)=2M\)，故至少一个必然遇到这一障碍。若要利用同等精度的实端界，需要专门消去幂矩。消去首层后，仍可能保留 \(p^k\) 分母。
