# 固定超越参数的无理性判据

设 \(x\) 是实数，取 \(c=\pi\)，符号 \(\epsilon=\pm1\)。对奇素数 \(p\) 令
\[
 A_{p,\epsilon}=\mathbb Z_{(p)}[x,c,(x^p-x-\epsilon c)/p].
\]
考虑是否存在保幺同态 \(A_{p,\epsilon}\to\overline{\mathbb F}_p\) 使 \(c\) 的像非零。以下三个条件等价。

1. \(x\notin\mathbb Q\)。
2. 至少有一对 \(p,\epsilon\) 存在这种同态。
3. 取某个固定符号后，在正自然密度的一组素数上存在这种同态。

若 \(x\) 超越，第三项可加强为除有限个素数外都存在。下述证明只需 \(c\) 超越。

## 与 Gamma 一阶项的联系

令 \(T=\log(1+t)\)，取辅助函数
\[
 F_\epsilon=\exp(-xT+\epsilon c(\sinh T-T)).
\]
对 \(x=\gamma\) 它保持 Gamma 对数的一阶项，高阶项已经改变。由[下降阶乘与分拆公式](gamma_anderson_reduction_zh.md)有
\[
 p![t^p]F_\epsilon\equiv x-x^p+\epsilon c\pmod{p\mathbb Z_{(p)}[x,c]}.
\]
故把前 \(p\) 项系数加入 \(\mathbb Z_{(p)}[x,c]\) 所得环恰为 \(A_{p,\epsilon}\)。

## 证明

若 \(x\) 有理，分母含 \(p\) 时环内有 \(1/p\)。其余情形下 \(x\) 的像在素域中，因而 \(c\) 的像必须为零。

若 \(x\) 是无理代数数，设其本原极小多项式为 \(h\)。对充分大 \(p\)，只要 \(\bar h\) 有根 \(a\notin\mathbb F_p\)，就能指定 \(x\mapsto a\)，把 \(w=(x^p-x-\epsilon c)/p\) 送到零。因为 \(c\) 超越，环是 \(\mathbb Z_{(p)}[x][w]\) 上的自由多项式构造，即 \(w\) 在 \(\mathbb Z_{(p)}[x]\) 上无关系。此时 \(c\mapsto\epsilon(a^p-a)\ne0\)。按 Chebotarev 密度定理，符合条件的是除去有限个坏素数后不完全分裂的素数，其密度为 \(1-1/[L:\mathbb Q]\)，\(L\) 是 \(h\) 的分裂域。

若 \(x,c\) 代数无关，则 \(x,w\) 是自由变量，每个 \(p\) 均可作上述代入。

余下 \(x,c\) 都超越且代数相关。令 \(H(X,Z)\) 为二者的本原不可约关系，\(d=\deg H\)。取一个符号使
\[
 H(X,\epsilon(U-X))
\]
作为 \(X\) 的多项式，其在 \(\mathbb Z[U]\) 中的各系数在 \(\mathbb Q[U]\) 上互素。这总能做到。若各系数有公共因子，由不可约性整个式子只能依赖于 \(U\)，即 \(H\) 是 \(X+\epsilon Z\) 的一元多项式。两种符号同时出现会迫使 \(H\) 为常数。

清去 Bézout 等式的分母后，在几乎所有 \(p\) 上各系数仍无公共根。取 \(p>d^2+d\)，排除使 \(H(X,0)\) 恒为零或使 \(Z\) 次数下降的素数。则
\[
 G(X)=\bar H(X,\epsilon(X^p-X))
\]
的次数为 \(p\deg_Z H+\deg_X\operatorname{lc}_Z H\ge p\)。在素域中的根必须是 \(\bar H(X,0)\) 的根，至多 \(d\) 个。每个这样的根 \(a\) 处，模 \((X-a)^p\) 有
\[
 G(X)\equiv\bar H(X,\epsilon(a-X)).
\]
右端为非零的至多 \(d\) 次多项式，故重数至多 \(d\)。总重数至多 \(d^2\)，于是存在根 \(a\notin\mathbb F_p\)。

最后需验证这个根给出实际环的同态。关系
\[
 H(X,\epsilon(X^p-X-pW))
\]
在 \(\mathbb Q[X,W]\) 不可约，因代换在有理数上可逆。模 \(p\) 为非零多项式 \(G\)，故在 \(\mathbb Z_{(p)}[X,W]\) 本原。由 Gauss 引理它生成全部关系。取 \(X\mapsto a,W\mapsto0\) 即可。

两个符号是为了得到域值点。例如 \(x=-c\) 且 \(\epsilon=1\) 时，关系约化为 \(X^p=0\)，在商环里 \(X\) 可以非零，映到域中只能为零。

## 限制

用 \(x=\gamma\) 时，同态存在性仍待独立证明。该判据不需要假设奇数阶 ζ 值的代数无关性。辅助级数与实际 Gamma 的高阶项不同，故无法由 Gamma 的几何性质直接推出所需的同态。
