# 可变实参数时区间长度的界限

在[有限区间估计](gamma_bessel_block_zh.md)中，取 \(0<\epsilon<2\)。对每个充分大的 \(M\)，取
\[
 L=\lfloor(2-\epsilon)M\log M\rfloor,\qquad
 Q=\operatorname{lcm}(1,\ldots,L).
\]
给定常数 \(A>0\)，存在随 \(M\) 变化的实数 \(y_M\) 使
\[
 \|y_M\|\ge\exp(-(4+o(1))M\log M),\qquad
 \max_{M\le n\le L} n^A\|y_M D_n\|<1 .
\]

## 构造

将[快速解](gamma_bessel_line_zh.md)按最后一个系数归一，写为
\(S=a_*D+b_*U+c_*V+d_*W+Z\)，其中 \(d_*=J/I\)。
取整数 \(T=\lceil L^{A+2}\rceil\)。将点
\[
 \big(\{hQb_*\},\{hQc_*\},\{hd_*\}\big),\qquad
 0\le h\le QT^3
\]
分入边长为 \(1/T,1/T,1/(QT)\) 的 \(QT^3\) 个小盒。取同盒两点之差，得到
\(1\le h\le QT^3\) 和整数 \(b,c,d\)，满足
\[
 |\beta|,|\delta|,|\eta|\le1/T,\qquad
 \beta=b-hQb_*,\quad \delta=c-hQc_*,\quad \eta=Qd-hQd_* .
\]
在整个区间内
\[
 k=bU+cV+QdW+hQ Z
\]
取整数值，因为 \(W,Z\) 只含由 \(H_n\) 带来的分母。减去 \(hQ S\) 后，利用 \(U=u-(J/I)D,\ V=v-D/I,\ W=2RD-e\)，得到
\[
 y_M=-hQa_*-\beta J/I-\delta/I+2R\eta,\qquad
 k-y_M D=hQS+\beta u+\delta v-\eta e.
\]
后三项合计 \(O(1/T)\)，而 \(hQ\le Q^2T^3\) 的对数至多 \((4-2\epsilon+o(1))M\log M\)。快速解在整个区间的绝对值至多 \(\exp((-4+o(1))M\log M)\)，故误差满足要求。

对任意整数 \(b_0\)，\(k-b_0 D\) 在 \(M,\ldots,M+4\) 上不能全零。因为五列的系数中最后一项为 \(hQ\ne0\)，且连续五项矩阵可逆。故取 \(b_0\) 为 \(y_M\) 的最近整数，至少一个下标满足 \(|y_M-b_0|D_n\ge1-o(1)\)，得所述下界。

同样，[长区间证明](gamma_bessel_block_zh.md)只在最后使用了 \(y\) 固定的假设。若长度系数为 \(2+\epsilon\) 且全段误差小于 \(\sigma n^{-6}\)，则参数距整数至多为 \(O(M^{-6}/D_{2M})\)。因此若统一要求 \(\|y_M\|\ge\exp(-5M\log M)\)，长度系数 2 是两侧估计的分界。此处没有从可变参数构造出一个固定实数反复实现短区间。
