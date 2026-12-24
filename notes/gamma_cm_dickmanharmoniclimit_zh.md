# 连续整数点插值的正项分解与三次尺度

沿用[对角插值](gamma_cm_dickmanharmonicpade_zh.md)记号，取 \(P_k=P_{k,0}\)，\(P_0=0,\ Q_0=1\)。相邻两阶的交叉乘积在 \(0,\ldots,2k\) 均消失，次数至多 \(2k+1\)。由无穷远首项比 \(3H_k\) 得
\[
 P_{k+1}Q_k-P_kQ_{k+1}
 =\frac3{k+1}\binom{2k+1}k\binom x{2k+1}.
\]
故对所有正整数 n，
\[
 H_n=\sum_{0\le k<n/2}\frac3{k+1}W_k(n),\qquad
 W_k(n)=\frac{\binom{2k+1}k\binom n{2k+1}}{Q_k(n)Q_{k+1}(n)}.
\]
在 \(2k\ge n\) 时令 \(W_k(n)=0\)。这是非负项之和。

## 极限

写 \(S_k(n)=Q_k(n)/\binom nk\)，则
\[
 S_k(n)=\sum_{j=0}^k\binom kj\binom{k+j}j
 \frac{\binom n{k-j}}{\binom nk},\qquad
 W_k(n)=\frac{\binom{n-k}{k+1}}{\binom n{k+1}S_k(n)S_{k+1}(n)}
\]
后一式用于 \(2k<n\)。当 \(k^3/n\to u>0\) 且 \(n\to\infty\)，有
\[
 S_k(n)\to I(u)=\sum_{j\ge0}\frac{u^j}{(j!)^2},\qquad
 W_k(n)\to g(u)=I(u)^{-2}.
\]
事实上第 j 项至多为 \((4k^3/n)^j/(j!)^2\)，而二项式比的损失至多 \(k(k+1)/(n-k)\)。这些估计给出紧区间内一致收敛，且 \(k^3\le n\) 时 \(1-W_k(n)=O((k+1)^3/n)\)（大 n）。在另一端，仅保留 \(S_k\) 的前两项便有 \(W_k(n)\le (1+k^3/n)^{-2}\)。

令 \(d=\lfloor n^{1/3}\rfloor\)，从 H 的和式减去 \(3H_d\)。由上述界控制两端并在中间作黎曼和，得到
\[
 2\gamma=\int_0^1\frac{1-g(u)}u\,du-\int_1^\infty\frac{g(u)}u\,du .
\]
左端来自 \(3H_d-H_n\to2\gamma\)。任取固定正数 x 并令 \(d^3/n\to x\)，同理有
\[
 H_n-\frac{P_d(n)}{Q_d(n)}\longrightarrow
 \int_x^\infty\frac{g(u)}u\,du.
\]
这个极限把正余项和欧拉常数放入同一个表达式。仍需能控制清分母后大小的算术估计。
