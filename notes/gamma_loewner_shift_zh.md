# 移动差商因子后的精确有理根

在[调和数差商矩阵](gamma_loewner_zh.md)的 \(0,\ldots,2r-1\) 节点上改用
\(f(z)=(z-M)(H_z-t)\)。对任意非负整数 \(M\) 定义
\[
 W_j=\binom rj\binom{2r-1-j}{r-1}\binom Mj,\qquad
 T_r(M)=2H_r+H_{r-1}-\frac{\sum_{j=0}^r W_j}{\sum_{j=0}^r(r-j)W_j}.
\]
则 \(T_r(M)\) 是行列式的唯一根。

沿用前篇的插值条件，设 \(B(z)=(z-M)Q(z)=\sum_{j=0}^r d_j\binom zj\)。要使 \((H_z-t)B(z)\) 在全部节点等于次数至多 \(r-1\) 的多项式，其第 \(r,\ldots,2r-1\) 阶差分必须为零。令 \(R(w)=\sum_{j=0}^r(-1)^jd_j/(w-j)\)。上面高于 \(r\) 的差分条件给出
\[
 R(w)=\frac{(Aw+B_0)\prod_{l=r+1}^{2r-1}(w-l)}{\prod_{j=0}^r(w-j)}.
\]
比较留数可知 \(d_j\) 正比于 \((Aj+B_0)\binom rj\binom{2r-1-j}{r-1}\)。因为 \(B(M)=0\) 且 \(W_0>0\)，必须 \(A\ne0\)，并有 \(\alpha=-B_0/A=\sum jW_j/\sum W_j<r\)。在 \(w=r\) 处有限部分除以留数为 \(1/(r-\alpha)-H_{r-1}-H_r\)，结合第 \(r\) 阶差分条件即得公式。

## 根经过欧拉常数附近时

设 \(U=M-r+1>0,\ \tau=r^3/U\)。当 \(\tau\to0\) 时，
\[
 T_r(M)=3H_r-1/r-U/r^3-1+
 \tfrac12(1-1/r)^2(1+1/r)+O(\tau).
\]
事实上写 \(V_l=W_{r-l}/W_r\)，则
\[
 V_0=1,\quad \frac{V_{l+1}}{V_l}
 =\frac{(r-l)^2(r+l)}{(l+1)^2(U+l)}\le\frac{\tau}{(l+1)^2}.
\]
故 \(V_1=\tau,\ V_2=\tau^2(1-1/r)^2(1+1/r)U/(4(U+1))\)，其余项及其一阶矩合计为 \(O(\tau^3)\)。对 \(\sum V_l/\sum l V_l\) 作除法即可。

因此取 \(M/r^3=3\log r+2\gamma-1/2+o(1)\) 时，\(T_r(M)\to\gamma\)。这个选择已经用到了目标常数。公式本身尚未给出足以排除有理性的高度与误差比。

[整数核验](../check_gamma_loewner.py)检查 \(1\le r\le8,\ 0\le M<30\) 的 240 组移动根，以及连续节点、不同分配和稀疏节点的原公式。
