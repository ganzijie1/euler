# 增长区间中的少量例外素数

设 \(20\log R\le J<R/100\)，\(D=2L_{\lfloor5RJ\rfloor}\)，\(P\) 为 \((R,2R]\) 内的素数集合。设 \(\lambda=t+\lambda_0\)，其中
\[
 |t|\le R^2,\qquad \lambda_0\in (D/\prod_{p\in P}p)\mathbb Z.
\]
在 \(R\le n\le5RJ\) 上设有[对偶近似](gamma_cubic_dual_linear_zh.md)，误差 \(\eta\le1/(100J)\)。若
\[
 2(|P|-1)\log J+\log(2R)<\log L_J ,
\]
则 \(D\mid\lambda_0\)。

固定 \(p\in P\)。取 \(1\le j\le J\)，使用 \(B_{jp}\)。其分母为 \(d_{jp}=4jp(jp+1)(2jp+1)\)，整除 \(D\)。确实三个连续相关因子两两互素，偶数因子乘二后仍不超过 \(5RJ\)。若某个其他 \(p'\in P\) 整除该分母，只可能来自 \(jp+1\) 或 \(2jp+1\)，各至多排除一个 \(j\)。至多共排除 \(2(|P|-1)\) 个下标。

对余下的 \(j\)，\(d_{jp}/p\mid\lambda_0\)。令 \(z_j\) 为 \(\lambda_0/(d_{jp}/p)\) 模 \(p\) 的中心代表，有
\[
 |z_j|\le p(4\eta+|t|/d_{jp}),\qquad
 j z_j\equiv \lambda_0/4\pmod p.
\]
由 \(d_{jp}\ge8j^3p^3\)，所有 \(|jz_j|<p/2\)。故这些整数 \(jz_j\) 全等于同一个整数 \(c\)。被保留下标的最小公倍数至少为 \(L_J/J^{2(|P|-1)}>2R\)，只能有 \(c=0\)。故 \(p\mid\lambda_0\)。对所有 \(p\) 使用这一论证即得结论，因为区间内每个 \(p\) 在 \(D\) 中恰出现一次。

特别在 \(J=\lceil20\log R\rceil\) 时，允许 \(|P|=o(\log R/\log\log R)\)。这排除了[线性区间的单素数例子](gamma_cubic_dual_sharp_zh.md)直接延伸到该区间的可能。假设中的分解对一般对偶关系还未证明。
