# 各素数处分别取极限的有理性判据

用[伴随矩阵](gamma_quantum_dualrec_zh.md)三行 \(A_J,B_J,D_J\)。对任意实数 \(\alpha\)，以下条件等价。
1. \(\alpha\) 有理。
2. 存在整数行 \(b_J\in\mathbb Z^3\)，满足
\[
 \|b_J-\alpha D_J\|_\infty=o(J^{-5}),
 \qquad b_J\longrightarrow0\quad\text{于每个 }\mathbb Q_p^3 .
\]
在第二项中，局部条件甚至可以放宽到对每个素数 p 存在依赖于 p 的无穷子列沿其趋于零。

若 \(\alpha\) 有理，则 \(D_J\) 的三个分量都含因子 \(M_J=J!J\)，故可最终取 \(b_J=\alpha D_J\)。反向，由[转移公式](gamma_quantum_primitive_zh.md)有
\[
 J^2 b_{J+1}-b_J P(J)=o(1)
\]
且为整数行，故最终为零。于是存在固定整数 \(a,b,c,d,\ d>0\)，使
\[
 d b_J=a A_J+b B_J+cD_J .
\]

令 \(T_J=\sum_{l=0}^{2J-1}(-1)^ll!\)，\(C_J=2H_J+H_{J-1}\)。将原始三列矩阵的末列减去 \(C_J\) 倍第一列，所得 H 的伴随矩阵三行为 \(A_J+C_JD_J,B_J,D_J\)。由[整数格基](gamma_quantum_exactbasis_zh.md)，H 可写为
\[
 H=U_J\begin{pmatrix}1&T_J&0\\0&M_J&0\\0&0&1\end{pmatrix},
 \qquad U_J\in\operatorname{GL}_3(\mathbb Z).
\]
于是 \(B_J\) 为本原行，\(A_J+C_JD_J+T_JB_J\) 为 \(M_J\) 的整数倍。对每个固定素数 p，因 \(v_p(C_J)\ge-\lfloor\log_p J\rfloor\)，可得
\[
 d b_J-(b-aT_J)B_J\longrightarrow0\quad\text{于 }\mathbb Q_p^3 .
\]
沿指定子列取极限。因 \(B_J\) 的 p 进最大范数恒为 1，必有
\(b=a\sum_{l\ge0}(-1)^ll!\) 在每个 \(\mathbb Q_p\) 成立。对任意正整数 N，截断后得到整数
\[
 b-a\sum_{l<N}(-1)^ll!\in N!\mathbb Z
\]
因为每个素数处都可被 \(N!\) 整除。左边为 \(o(N!)\)，故最终为零，再相减得 \(a=b=0\)。于是 \(d\alpha=c\)。

## 单独使用指数积分的形式

置 \(G=E_1(1)\)。令 \(z_J\) 为 \(GD_J\) 逐分量最近的整数行。由 \(\operatorname{Ein}(1)=G+\gamma\) 以及
\(A_J+\operatorname{Ein}(1)D_J=O(e^{-\epsilon J})\)，
得到 \(\gamma\) 有理的充要条件
\[
 \|z_J-GD_J\|_\infty=o(J^{-5}),\qquad
 z_J-T_J B_J\longrightarrow0\quad\text{于每个 }\mathbb Q_p^3 .
\]
确实，取 \(b_J=-A_J-z_J\) 就可应用本篇判据。若 \(\gamma\) 有理，则充分大 J 时 \(z_J=-A_J-\gamma D_J\)，故第一条件还可加强为指数小。

这给出从实数关系到局部关系的一个精确判定问题。尚未证明 \(E_1(1)\) 违反其中一个条件。
