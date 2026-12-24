# 量子联络的有限次数同余

沿用[完整矩阵的系数展开](gamma_quantum_twosides_zh.md)。以下计算只用有理数，不假定全球比较。取奇素数 \(p\)，令 \(n=pd+r\)，\(1\le d<p,\ 0\le r<p\)。记
\[
 W=((p-1)!+1)/p,\quad C=\binom{2d}d,\quad H_j=\sum_{i=1}^j1/i.
\]
对 \(a\in\mathbb Z_p\) 归一化下左项，得到
\[
 T_n(a)=\frac{p(n!)^2}{\pi_p^{2n}}[t^{2n}](\Phi_{p,a})_{21}
 =\sum_{j=0}^d w_j\{2(pH_{n-pj}-H_j)+(p-1)a\},
\quad w_j=\left(\frac{n!}{(n-pj)!p^j j!}\right)^2.
\]
则有
\[
 \boxed{T_n(a)\equiv C\{2pW+(p-1)a[1+pd(H_r-W)]\}\pmod{p^2}.}
\]

## 证明

剥离阶乘中所有 \(p\) 的倍数，剩余部分每满一段的乘积
\(\prod_{i=1}^{p-1}(bp+i)\equiv (p-1)!\pmod{p^2}\)，因为 \(H_{p-1}\equiv0\bmod p\)。末尾长度为 \(r\) 的乘积为 \(r!(1+bpH_r)\bmod p^2\)。相除并平方得
\[
w_j\equiv\binom dj^2(1+2pj(H_r-W)),\quad
pH_{n-pj}\equiv H_{d-j}+pH_r\pmod{p^2}.
\]
以 \(B_j=\binom dj^2\) 为权，权和为 \(C\)，一阶矩为 \(dC/2\)。差 \(H_{d-j}-H_j\) 的加权和由反对称性为零。其一阶矩为 \(-C/2\)，只需对恒等式
\[
\sum_j j\binom{d+x}j\binom{d-x}{d-j}
=(d+x)\binom{2d-1}{d-1}
\]
在零点求导，左端导数中的调和数差为 \(H_j-H_{d-j}\)。代回即得公式，全程无需除以 \(C\)。

## 对有理斜率的限制

当 \(1\le d\le(p-1)/2\) 时 \(C\) 为单位。故所有这些 \(T_n(a)\) 同时模 \(p^2\) 为零当且仅当 \(a\equiv 2pW\bmod p^2\)。若 \(d>(p-1)/2\)，则 \(v_p(C)=1\)，模 \(p^2\) 只能检验 \(a\equiv0\bmod p\)。

若 \(a\) 为单位且 \(1\le d\le(p-1)/2\)，Legendre 公式给出完整系数的精确赋值
\[
v_p([t^{2n}](\Phi_{p,a})_{21})=-1+\frac{2(d+r)}{p-1}.
\]
因此每个固定非零有理斜率在充分大的素数处，至少有 \((p-1)(p-3)/8\) 个 \(p\le n<p^2\) 使系数非整，取 \(d+r<(p-1)/2\) 即可。有限个非整系数与过收敛性相容。此处检验与实端衰减解的联系仍待证明，且同余式显示这些不同次数的约束在此精度只给出同一条斜率条件。

[精确分数检验](verify_gamma_quantum_triangle.py)分别核对常数项及斜率系数，涵盖从 3 到 31 的奇素数以及全部 \(0\le n<p^2\)。当 \(d=0\) 时直接用 \(T_n(a)=2pH_r+(p-1)a\)。
