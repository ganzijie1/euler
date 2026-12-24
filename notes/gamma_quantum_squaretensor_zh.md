# 二次张量的整数距离无条件下界

沿用[变阶判据](gamma_quantum_stair_zh.md)的 \(H_j,B_j\)。设 \(t\in\mathbb R\)。则
\[
 \|t B_j^\top B_j\|_{\mathbb Z^{3\times3}}=o(j^{-10})
 \quad\Longrightarrow\quad t\in\mathbb Z .
\]
证明也适用于[临界参数](gamma_quantum_endpoint_zh.md)。

## 最近整数矩阵

记 \(Z_j\) 为逐项最近整数矩阵。因为 \(H_{j+1}=H_jP_j/d_j\)，所以
\[
 d_j^2 Z_{j+1}-P_j^\top Z_jP_j=o(1)
\]
是整数矩阵，最终为零。故存在固定有理对称矩阵 R 使 \(Z_j=H_j^\top R H_j\)。记 \(E_{22}=e_2e_2^\top\)，则
\[
 H_j^\top (R-tE_{22})H_j=o(1).
\]

令 \(f=\operatorname{Ein}(1)\)，\(w=(-f,e^{-1},1)^\top\)。[三列尺度](gamma_quantum_balancedbasis_zh.md)给出
\[
 F_j w=Z W,\qquad H_j^{-1}=-F_j/M,\qquad
 \|H_j^{-1}w\|\le j^{O(1)}/A^2,\quad
 \|H_j^{-1}\|\le j^{O(1)}X/M .
\]
其中 \(A=(j+h)!/h!, X=A\exp(2\sqrt s), Z=M/A^2\)。
因此
\[
 (R-tE_{22})w=(H_j^{-1})^\top
 (Z_j-tB_j^\top B_j)H_j^{-1}w\longrightarrow0 .
\]
左边是常向量。其第一、三行由 \(1,e^{-1},f\) 的[有理线性独立性](gamma_quantum_pathmeasure_zh.md)迫使 R 的第一、三行都为零。对称性及第二坐标给出 \(R=tE_{22}\)。由 \(B_j\) 本原，\(B_j^\top B_j\) 的各项公因子为 1，故 t 是整数。

## 对一次判据的限制

若 \(\gamma\) 有理，则 \(g=eE_1(1)\) 属于[一次见证群](gamma_quantum_witness_zh.md)。但 \(0<g<1\)，所以二次张量的相同参数必不满足上述逼近。由一次最近整数向量构造二次逼近时，误差会乘上 \(B_j\) 的高度，现有一次上界无法控制这个乘积。
