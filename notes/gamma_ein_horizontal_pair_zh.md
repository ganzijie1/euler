# 不同有理平移的小向量不能同时保留目标项

沿用[第一行](gamma_ein_horizontal_rows_zh.md)的 \(T(c),w,\eta\)。给定不同的固定有理数 c 和 d，取 \(0<\alpha<\eta/4\)。对所有充分大的 n，不会同时存在整数列 v 和 u，使
\[
 \max(\|v\|_\infty,\|u\|_\infty)\le e^{\alpha n},
 \qquad T(c)v,\ T(d)u\in\mathbb Z,\qquad (wv)(wu)\ne0.
\]
若要求 \(v=u\)，则允许 \(0<\alpha<\eta/2\)。

## 所用的实下界

固定非零有理数 \(x=a/b\)，其中 b 正。对任意 \(\epsilon>0\) 和整数 \(Q\ne0,P\)，有
\[
 |Qe^x-P|\gg_{\epsilon,x}|Q|^{-1-\epsilon}.
\]
这里可直接用[对角 Padé 公式](gamma_ein_horizontal_zh.md)。将其 \(A_{m,m}, B_{m,m}\) 在 x 处的值乘 \(b^m\)，得到整数 \(A_m,B_m\)，绝对值至多 \(\exp(m\log m+O_x(m))\)。积分余项的绝对值至多 \(\exp(-m\log m+O_x(m))\)。相邻两对线性独立，因为交叉行列式是次数至多 \(2m+1\)、原点消失阶恰为 \(2m+1\) 的多项式乘非零常数。选最小的充分大 m 使两个余项的上述统一上界低于 \(1/(2|Q|)\)，则 \(m\log m=\log|Q|+o(\log|Q|)\)。选使 \(QA_j-PB_j\ne0\) 的一对，整数下界即给出结论，小 Q 由相同论证保证非零。

## 比较

写 \(A=T(c)v,\ B=T(d)u,\ V=wv,\ U=wu\)。由第一行估计，A、B 非零，且
\[
 |BV e^{d-c}-AU|\le \exp((2\alpha-\eta+o(1))n),\qquad
 |BV|\le\exp((2\alpha+o(1))n).
\]
取足够小的 \(\epsilon\) 即矛盾。同列时约去 \(V=U\)，两个估计中的 \(2\alpha\) 均可换为 \(\alpha\)。

特别地，若 \(\gamma\) 是有理数，则对每个固定有理 \(c\ne\gamma\)，单独用 \(e^{\gamma-c}\) 的下界就能排除 \(\alpha<\eta/2\) 的非零目标。对 \(c=\gamma\)，则有 \(T(c)v=nwv\)。这里的阻碍是构造出保留目标项的整数列。
