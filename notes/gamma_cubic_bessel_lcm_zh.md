# 固定调和数公共分母时的稀疏修正

沿用[短段构造](gamma_cubic_bessel_match_zh.md)，取 \(D=\operatorname{lcm}(1,\dots,4x)\)，\(x\) 为二幂。写 \(U\) 为 \((4x)!\) 的奇数部分。则
\[
 \sum_{j=0}^{4x}\mathbb Z w_j=U^{-3}\mathbb Z .
\]
所有 \(w_j\) 都是格中的数，因为二进赋值非负，奇部分分母整除 \(U^3\)。而 \(w_0=1,\ w_{4x}=2^a/U^3\)，\(a\ge0\)，已生成整个格。

所以对任何有理目标 \(t\)，在仅允许 \(v_j\in D^{-1}\mathbb Z\) 时，可精确实现
\[
 B+\sum v_j w_j=tA
\]
当且仅当 \(DU^3At\in\mathbb Z\)。特别地，所有分母整除 \(D\) 的目标都可达到。这里 \(A,B\) 是截断后的值。

## 同时控制大小和位置

给定 \(0<\epsilon<1\)。取一列从 \(0\) 到 \(4x\) 并经过 \(x\) 的下标，间隔至多 \(g=\lfloor\epsilon x/(12\log(4x))\rfloor\)，取点数 \(O_\epsilon(\log x)\)。用首尾两项构造初始表示。对相邻点 \(r<s\) 可作
\[
 (Dv_r,Dv_s)\mapsto(Dv_r+k x^{3(s-r)},Dv_s-k(s!/r!)^3),\qquad k\in\mathbb Z.
\]
从两端向 \(x\) 逐点舍入，除 \(x\) 外的系数绝对值至多 \((4x)^{3g}/(2D)\)。再用 \(A/w_x\le4x+1\)，得
\[
 \max |v_j|\le(4x+1)|t-R|+e^{-(4-\epsilon)x}
\]
对充分大 \(x\) 成立。这里用到 \(\log D=4x+o(x)\)。

尤其取 \(t\) 为 \(R\) 最接近的 \(1/D\) 网格点，可在 \(O_\epsilon(\log x)\) 处改动，所有改动均至多 \(e^{-(4-\epsilon)x}\)（构造中先将 \(\epsilon\) 减半）。而[间隔下界](gamma_cubic_bessel_gaps_zh.md)强迫改动数至少为常数乘 \(\log x\)。

原始三阶误差在 \(e^{-9x/2+o(x)}\) 量级，严格小于本节获得的修正上界。若要保住此精度，还需要使加权改动的总和发生更强抵消。

[整数复核](verify_gamma_cubic_bessel_lcm.py)对 \(x=8,16,\ldots,512\) 的七个二幂逐一检查了最终等式和系数上界。最后一组采用 129 个候选位置，公共分母有 2945 个二进制位，最大系数分子有 479 个二进制位。
