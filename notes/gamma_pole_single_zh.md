# 单层极点格的最小高度

仅要求 \(T\) 保持第 \(M\) 层 \(\Lambda_M^{\otimes d}\)，在该层基下计量高度。取 \(c\) 为固定有理数，比较矩阵为实矩阵，且 \([N_d,T]\ne0\)。任意 \(d\ge1\)，充分大时最小高度恰为
\[
 \left|\operatorname{num}(H_M-c)\right|,
\]
其中分子按既约分数取。该最小值的对数为 \(M+o(M)\)。

记 \(S=E(-H_M)TE(H_M)\)，则 \(S\) 整系数，比较矩阵变成 \(P_{c-H_M}^{\otimes d}S(P_{c-H_M}^{\otimes d})^{-1}\)。按[最低非零交换子](gamma_pole_real_zh.md)的证明，存在非零整矩阵 \(A\) 且 \(S_{r+1}=(c-H_M)A\)。于是有上述下界。写 \(c-H_M=f/g\) 既约，\(g>0\)。取
\[
 S=\begin{pmatrix}g&0\\f&0\end{pmatrix}\otimes I^{\otimes(d-1)} .
\]
当 \(H_M>1+c\) 时，最大条目绝对值等于 \(|f|\)，比较矩阵有理。

## 分母规模

记 \(D_M=\operatorname{den}(H_M-c)\)。上界 \(D_M\mid \operatorname{den}(c)L_M\)。对 \(p>M^{2/3}\) 且 \(p\le M\) 的素数，取 \(k=\lfloor M/p\rfloor\)，则 \(p(H_M-c)\equiv H_k\bmod p\)。因此若 \(p\nmid D_M\)，该素数必整除 \(H_k\) 的分子。由 \(\log L_k=O(k)\) 得
\[
 \sum_{\substack{M^{2/3}<p\le M\\p\nmid D_M}}\log p
 \le\sum_{k\le M^{1/3}}\log\operatorname{num}(H_k)=O(M^{2/3}).
\]
小素数及高次素数幂在 \(\log L_M\) 中总贡献也为 \(O(M^{2/3})\)。故 \(\log D_M=\log L_M+O_c(M^{2/3})\)。分子比它多出 \(\log|H_M-c|=O_c(\log\log M)\)，结论由素数定理得到。

这一高度用第 \(M\) 层的基计量。若另要求第零层整性且按第零层计量，把[全部层的公式](gamma_pole_optimum_zh.md)中的 \(J\) 换为 \(\operatorname{lcm}(\operatorname{den}(c),\operatorname{den}(H_M))\) 即可，因 \(M\ge2\) 时调和数分母为偶数。
