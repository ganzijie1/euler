# 二次张量中的两个下标可以相隔多远

取[变阶序列](gamma_quantum_stair_zh.md)的原始版本，记 \(m=m(j)=\lfloor c\sqrt j/\log j\rfloor\)，\(c>0\)，仅考察充分大的 j。定义
\[
 S_c=\{t\in\mathbb R:\|tB_j^\top B_{m(j)}\|_{\mathbb Z^{3\times3}}=o(j^{-10})\}.
\]
则
\[
 S_c=\begin{cases}
 \mathcal S,&0<c\le\sqrt2,\\
 \mathbb Z,&c>\sqrt2,
 \end{cases}
\]
其中 \(\mathcal S\) 是[一次见证群](gamma_quantum_witness_zh.md)。

## 先将矩阵压缩成一行

因 \(m(j+1)-m(j)\) 最终为 0 或 1，分别使用单位转移和原序列转移。按[二次张量证明](gamma_quantum_squaretensor_zh.md)，最近整数矩阵最终有
\[
 Z_j=H_j^\top R H_m
\]
其中 R 是固定有理矩阵，这次不要求对称。令 \(w=(-\operatorname{Ein}(1),e^{-1},1)^\top\)。有
\[
 w^\top(R-tE_{22})=(H_j^{-1}w)^\top
 (Z_j-tB_j^\top B_m)H_m^{-1}\to0 ,
\]
因为右边第一因子为 \(\exp(-(2+o(1))j\log j)\) 以内，末因子至多为 \(\exp(O(\sqrt m))\)。由 w 的三个坐标在有理数上线性独立，R 的第一、三列为零。写 \(R=r e_2^\top\)，则 \(Z_j=(r^\top H_j)^\top B_m\)。由 \(B_m\) 本原，\(r^\top H_j\) 为整数行。它与 \(tB_j\) 的差为 \(o(j^{-10})\)，故 \(t\in\mathcal S\)。

## 精确比较

若 \(t\in\mathcal S\setminus\mathbb Z\)，则[一次分类](gamma_quantum_witness_zh.md)的最近整数行满足
\[
 r^\top H_j-tB_j=a(1,g,\gamma)H_j,\qquad a\ne0 .
\]
这是因为若 \(a=0\)，原始整数条件会迫使 t 为整数。其范数对数为
\[
 -2\sqrt{s_j}+O_t(\log j)
 =-\sqrt{2j}+O_t(\sqrt j/\log j).
\]
而
\[
 \log\|B_m\|_\infty
 =2m\log m+O(m)
 =c\sqrt j-2c\sqrt j\frac{\log\log j}{\log j}
 +O_c(\sqrt j/\log j).
\]
两式相加，在 \(c\le\sqrt2\) 时比任意固定负倍数的 \(\log j\) 更小。因此直接用一次最近整数行和 \(B_m\) 作外积即可。在 \(c>\sqrt2\) 时相加趋于正无穷，与第一节强制给出的最近整数矩阵矛盾。整数 t 始终可以取，证明完成。

所以将下标降到无条件排除非整数参数的边界，仍留下与一次判据相同的问题。
