# 实现末端的最小步长

给定 \(1\le r\le n\)，用[相邻分母比](gamma_cm_gregoryradix_zh.md)的 \(T_j,D_j,b_j\)。末端修正 \(\sum_{j=r}^n c_jT_j\) 的取值恰为 \(D_r^{-1}\mathbb Z\)。对于 \(y=1/D_r\)，还可要求
\[
 |c_j|\le b_j/2\ (r\le j<n),\qquad
 |c_n|\le 1+\frac n2\sum_{j=r}^{n-1}\frac{b_j}j .
\]
从 \(j=r\) 开始，若余数为 \(y_j\)，则选取
\[
 c_j\equiv D_j y_j (D_j T_j)^{-1}\pmod{b_j}
\]
的平衡代表，更新 \(y_{j+1}=y_j-c_jT_j\)。末项 \(T_n=1/n\) 正好消去余数。由 \(B_i<0\ (i\ge1)\) 且 \(\sum_{i\ge1}|B_i|=1\)，有 \(0<T_j\le1/j\)，所以得到界。

[验证](verify_gamma_cm_gregoryunit.py)在 \(N=2048,\ r=1877\) 得到分母 1864 位的最小步长，系数绝对值至多 21388800。引入全体整数修正后，若已有 \(S\in D_r^{-1}\mathbb Z\)，最小绝对误差就是
\[
 D_r^{-1}\operatorname{dist}(D_r L\gamma,\mathbb Z).
\]
因此这项自由度足以完成任意舍入。用它证明无理性还需要独立获得距离严格大于零且趋于零的子列。
