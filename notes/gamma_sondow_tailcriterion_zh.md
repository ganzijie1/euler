# 二阶平移的有界整数表示与欧拉常数无理性

设 \(H_j=\sum_{i=1}^j1/i\)，对正整数 \(j\) 记
\[
 r_j=H_{j-1}+4H_j+H_{j+1},\qquad m_j=j(j+1).
\]
以下条件等价。

1. \(\gamma\) 无理。
2. 对任意正整数 \(J\) 和任意 \(a\in\mathbb Q/\mathbb Z\)，存在有限支撑的整数 \(b_j\)（\(j\ge J\)），满足
\[
 |b_j|\le j^{5/2},\qquad \prod m_j^{b_j}=1,\qquad
 \sum b_j r_j\equiv a\pmod1 .
\]
3. 条件 2 中仅要求 \(a=1/p\bmod1\)，其中 \(p\) 遍历素数。
4. 对每个 \(J\)，存在同样受限的有限支撑整数权重满足
\[
 \prod_{j\ge J}[j(j+1)]^{b_j}=2,\qquad
 \sum_{j\ge J} b_j(H_{j-1}+4H_j+H_{j+1})\in\mathbb Z.
\]

这里 \(5/2\) 可换成任意固定 \(2<\beta<3\)。这把[首项证书](gamma_sondow_leading_zh.md)的问题改写为从任意远的区间出发，表示指定有理余数。证明不提供最后一个下标的上界。

## 有理性带来的障碍

对[二阶平移积分](gamma_cm_mixedplateau_zh.md)有
\[
 I_{2,j-1}=6\gamma-r_j+3\log m_j,\qquad
 0<I_{2,j-1}\le 1/(j^2(j+1)^2).
\]
若 \(6d\gamma\in\mathbb Z\) 且 \(d\) 为正整数，取 \(p\nmid d\) 的素数。条件 3 给出
\[
 0<\|d/p\|\le d\sum_{j\ge J} j^{\beta-4}\longrightarrow0,
\]
矛盾。

对条件 4，把左边换成 \(\|3d\log 2\|\)。这也是正数，因为 \(\log 2\) 无理。

## 对偶序列

取离散群 \(G=\mathbb Q/\mathbb Z\oplus\mathbb Q_{>0}^{\times}\)，\(g_j=(r_j\bmod1,m_j)\)。每个圆群同态可写作 \((\chi,u)\)，其中 \(u(ab)=u(a)+u(b)\)。证明若
\[
 \|\chi(r_j)+u(m_j)\|=o(j^{-2}),
\]
则 \(\chi(x)=cx\)，\(6c\gamma\in\mathbb Z\)，\(u(k)=-3c\log k\bmod1\)。

确实，[有理修正](gamma_sondow_integerpart_zh.md)在 \(n=2\) 时给出 \(F=1+t\)，每个修正 \(B_j\) 的系数绝对值之和有统一上界，涉及的平移均不小于 \(j\)，且乘法分量恒为一。故[圆群同态引理](gamma_sondow_character_zh.md)给出 \(\chi(x)=cx\)。令 \(v(k)=u(k)+3c\log k\)。由积分公式，
\[
 v(j)+v(j+1)\longrightarrow-6c\gamma\bmod1 .
\]
相减得 \(v(j+2)-v(j)\to0\)。取偶下标得 \(v(j+1)-v(j)\to0\)。因此 \(2v(j)\) 有极限，比较 \(j\) 和 \(kj\) 得 \(2v(k)=0\)。于是 \(v(j+1)-v(j)\) 最终为零，再比较 \(j,kj\) 得 \(v=0\)。反向直接代入可知上述每个同态都满足衰减条件。

## 从有限表示失败构造同态

取 \(2<\alpha<\beta\)，选正整数 \(h\) 使 \(2h(\beta-\alpha)>\beta+1\)。在紧对偶群 \(X=\widehat G\) 的归一化 Haar 测度上，取 \(N\ge J\) 并使用概率密度
\[
 \frac1{Z_N}\prod_{j=J}^N f_j(x(g_j)),\qquad
 f_j(t)=\left|\frac1{L_j}\sum_{k=0}^{L_j-1}e^{2\pi i kt}\right|^{2h},
 \quad L_j=1+\lfloor j^\beta/h\rfloor .
\]
每个因子的傅里叶系数非负，支撑在 \(|b_j|\le j^\beta\)。常数项至少为 \(1/(2hL_j+1)\)，因为全部系数和为一且常数项最大。若 \(g=(a,1)\) 无所需表示，正交性给出每个 \(N\) 下 \(\mathbb E_N e^{2\pi i x(g)}=0\)。

在 \(\|t\|>j^{-\alpha}\) 时，几何级数估计给出 \(f_j(t)\ll_h j^{-2h(\beta-\alpha)}\)。从乘积中去掉第 \(j\) 个因子，原归一化常数至少为去掉后的常数乘该因子的常数项，因为所有傅里叶系数非负。因此对 \(J\le j\le N\)，
\[
 \Pr_N(\|x(g_j)\|>j^{-\alpha})\ll_h j^{\beta-2h(\beta-\alpha)}.
\]
取弱收敛子列，因 \(G\) 可数，\(X\) 紧且可度量。开集上的概率上界传到极限。由可求和性，极限测度几乎处处给出 \(\|x(g_j)\|=o(j^{-2})\)。若 \(\gamma\) 无理，前节表明测度只能集中在零同态，故 \(e^{2\pi i x(g)}\) 期望为一，矛盾。

更强地，在无理假设下，对每个固定 \(J\)，上述加权表示数与零元加权表示数之比趋于一。独立证明这种表示存在性仍是未解决的步骤。

同一论证适用于任意固定目标 \(g\in G\)，特别是条件 4 的 \(g=(0,2)\)。[精确检验](verify_gamma_sondow_producttwo.py)在 \(J=5,10,20,30,50\) 找到条件 4 的表示，分别只用到 \(34,39,49,59,99\)。最后一组的权重和为 \(-352\)，调和数加权和为 \(-1217\)，得
\[
 |-2112\gamma+1217+3\log2|<0.000425 .
\]
计算仅使用整数和有理数。这些有限例子不能推出全部 \(J\) 的表示。
