# 平方下标法的非负多变量多项式

设 \(w_j=j,\ X_j=2jH_j-jH_{j^2-1}-1\)，在 \(m\le j\le2m\) 上取整数数组 \(C_{j_1,\ldots,j_r}\)。记
\[
 P(y)=\sum_{\boldsymbol j} C_{\boldsymbol j}\prod_{i=1}^r(X_{j_i}-j_i y),
 \qquad F(\boldsymbol x)=\sum_{\boldsymbol j} C_{\boldsymbol j}\prod_{i=1}^r j_i x_i^{j_i}.
\]
假设 \(P(y)\) 的最高两项系数为整数，\(\deg P=r\)，且 \(F\ge0\) 于 \([e^{-4},1]^r\)。若 \(r=o(m/\log m)\)，则
\[
 P(\gamma)\ge e^{0.027m}
\]
对充分大 \(m\) 成立。特别地，允许把一阶近似相乘后再作整数组合，若以上条件保持，仍然不能得到趋零的值。

## 一元正泛函

在仅含 \(x^m,\ldots,x^{2m}\) 的实多项式空间上定义
\(\mathcal L(x^j)=X_j/j-\gamma\)。
由[区间估计](gamma_square_kernel_zh.md)的解析部分，对 \(f\ge0\) 于 \([e^{-4},1]\)，有
\[
 \mathcal L(f)\ge c m^{-4}\sup_{[0,1]}|f|
 \ge c m^{-4}f(1).
\]
此处不要求 \(f\) 的系数有理。依次对各变量施加 \(\mathcal L\)，其余变量上的非负性保持，最终得到 \(P(\gamma)\)。对每个 \(i\)，先施加其他变量上的泛函，每一步以在 1 处取值的下界代替，再用剩余泛函的正性，得到
\[
 P(\gamma)\ge(c m^{-4})^{r-1}\mathcal L(F_i),
 \qquad F_i(x)=F(1,\ldots,1,x,1,\ldots,1).
\]

## 最高两项系数

令 \(G=\sum_i F_i=\sum_j j b_j x^j\)，则 \(b_j\) 都是整数，且
\[
 \sum j b_j=r(-1)^r[y^r]P\ne0,\qquad
 \sum b_jX_j=(-1)^{r-1}[y^{r-1}]P\in\mathbb Z .
\]
应用[平方下标权重下界](gamma_square_height_zh.md)和一元区间估计，得到
\[
 rP(\gamma)\ge (cm^{-4})^{r-1}\mathcal L(G)
 \ge (cm^{-4})^{r-1}\exp((2\sqrt2-2.801-o(1))m).
\]
所给条件下得到结论。这个论证不涵盖 \(P\) 次数下降或多变量核变号的情形。

## 只消去最高次项

若 \([y^r]P=0\)，但 \([y^{r-1}]P\in\mathbb Z\setminus\{0\}\)，在[稀疏化假设 (S)](gamma_square_sparse_zh.md) 下仍能排除趋零。当 \(r=o(m/\log m)\) 时，
\[
 P(\gamma)\ge e^{0.027m}
\]
对充分大的 \(m\) 成立。因为此时一元切片之和 \(G\) 总质量为零，其有理项是非零整数，稀疏化结论强迫它的最大模大于 \(e^{0.0275m}\)。再用一元正泛函即可。

特别地，在 (S) 下，对 \(r=2\) 及非零 \(P\in\mathbb Z[y]\)，若二元核非负，\(P(\gamma)\) 不可能介于 0 与 1 之间。二次和一次情形分别由上面两个估计处理，常数情形直接由整性得到。
