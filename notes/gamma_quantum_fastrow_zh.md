# 仅用本原整数行和 4 的幂检测欧拉常数

取[伴随矩阵](gamma_quantum_dualrec_zh.md)第二行 \(B_J\)。它完全由整数递推及初值确定。令 \(g=eE_1(1)\) 为 Gompertz 常数。以下三项等价。
1. \(\gamma\in\mathbb Q\)。
2. \(\|gB_J\|_{\mathbb Z^3}=O(4^{-J})\)。
3. 存在非整数实数 \(\alpha\) 使 \(\|\alpha B_J\|_{\mathbb Z^3}=O(4^{-J})\)。

所以无理性问题等价于证明一个纯整数序列给出的实数加法群恰为 \(\mathbb Z\)。这里常数 4 处于两种误差之间。

## 区分两个尺度

暂写 \(f=\operatorname{Ein}(1)=\gamma+g/e\)。在 \(F_J(1)\) 中以列向量 \(u,v,w\) 记三列，令 \(l=w-fu+v/e\)，则由叉积有
\[
 A_J+fD_J=v\times l,\qquad B_J-D_J/e=l\times u .
\]
行列间的转置省略。由[三列界](gamma_quantum_balancedbasis_zh.md)，对 \(h=J-1\) 取
\[
 u=XU,\quad v=gu+YV,\quad l=ZW .
\]
其中 \(U,V,W\) 组成行列式绝对值为 1 的矩阵，元素及逆矩阵元素至多按 J 的固定幂次增长。于是
\[
 \begin{split}
 A_J+\gamma D_J+gB_J&=YZ\,V\times W ,\\
 B_J-D_J/e&=XZ\,W\times U .
 \end{split}
\]
两叉积的最大范数都介于 J 的正负固定次幂之间，由行列式下界及元素上界即得。又
\[
 XZ=\frac{J}{\binom{2J-1}{J-1}}e^{2\sqrt{s}},\qquad
 YZ=\frac{J}{\binom{2J-1}{J-1}}e^{-2\sqrt{s}},
 \quad s=\frac{J^2}{2J-1}.
\]
因而第一式右边的大小为 \(4^{-J}e^{-\sqrt{2J}+O(\log J)}\)，第二式为 \(4^{-J}e^{\sqrt{2J}+O(\log J)}\)。

若 \(\gamma\) 有理，则 \(\gamma D_J\) 最终为整数行，由第一式得到第二项。由 \(0<g=\int_0^\infty e^{-t}/(1+t)\,dt<1\) 即有第三项。

## 逆向

若存在第三项中的 \(\alpha\)，取最近整数行 \(z_J\)。由[转移递推](gamma_quantum_primitive_zh.md)，有固定有理数 a、b、c 使充分大 J 时
\[
 z_J=a A_J+b B_J+cD_J.
\]
这利用了 \(J^2 z_{J+1}-z_J P(J)\) 为趋于零的整数行。于是
\[
 z_J-\alpha B_J=
 (c-a\gamma+(b-\alpha-ag)/e)D_J
 +(b-\alpha-ag)(B_J-D_J/e)
 +a(A_J+\gamma D_J+gB_J).
\]
由 \(\|D_J\|_\infty\to\infty\) 得第一项系数为零。按两种指数尺度，第二项系数同样必须为零。故 \(c=a\gamma,\ b-\alpha=ag\)。若 \(a=0\)，则 \(z_J=bB_J=\alpha B_J\)，而[本原性](gamma_quantum_dualplaces_zh.md)要求 \(\alpha\) 是整数。故 \(a\ne0\)，得到 \(\gamma=c/a\in\mathbb Q\)。

这条判据没有证明第三项不可能。若能排除所有非整数的快速逼近，才可得到无理性。
