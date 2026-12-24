# 矩阵指数第一行的整数组合

记 \(M\) 为[未加权矩阵](gamma_ein_horizontal_entry_zh.md)，\(D_j=\binom{n+j}j\)，\(k=\lceil2n/\log n\rceil\)，固定有理 c。记
\[
 T=e_0^\top\sum_{\ell=0}^k(M-cI)^\ell/\ell!,\qquad w_j=(-1)^j .
\]
则对 \(0\le j<n\) 一致有
\[
 |T_j-ne^{\gamma-c}w_j|\ll_c n^C D_j/D_n .
\]
事实上[左行估计](gamma_ein_horizontal_entrysharp_zh.md)中的 \(d_i\) 由同一求和给出 \(|d_i|\ll n^C D_i/D_n\)。对行范数 \(\sum |v_i|/D_i\)，右乘 M 的算子范数为 \(O(\log n)\)，因为上三角的行和在换权后只会减少，下三角每项只剩步长的倒数。于是常数变易公式给出所述界。截断误差由通常的行和范数控制为 \(\exp((-2+o(1))n)\)。

取 \(m=\lfloor n/2\rfloor\)，仅用前 m 列。由二项式的 Stirling 公式，\(D_m/D_n=\exp(-(\eta+o(1))n)\)，其中
\[
 \eta=\log4-\tfrac32\log(3/2)-\tfrac12\log2>0.43 .
\]
所有满足 \(\|v\|_\infty\le e^{0.4n}\) 的整数列都满足
\[
 |Tv-ne^{\gamma-c}wv|\le e^{-0.02 n}
\]
对充分大的 n 成立。若 \(\gamma=c\) 且 \(Tv\in\mathbb Z\)，则必有 \(Tv=nwv\)。

## 计数能保证多少

对任意 c，甚至无须有理性假设 \(\gamma=c\)，就可找到至少 \(m-O_c(n/\log n)\) 个线性无关的上述小向量，同时满足 \(Tv=wv=0\)。令 \(H=\lfloor e^{0.4n}\rfloor\)，遍历 \([0,H]^m\) 内的整数点。T 的各项有公共分母 \(B\) 满足 \(\log B=O_c(nk)\)，来自[整数换基](gamma_ein_horizontal_taylordensity_zh.md)。所以 \((Tv,wv)\) 最多有 \(\exp(O_c(nk))\) 个取值。选最大纤维，若其仿射维数为 r，选取 r 个坐标在该纤维上单射，故
\((H+1)^r\ge(H+1)^m\exp(-O_c(nk))\)。在该纤维取差即可。

因此仅凭这些小向量的数目，仍未找到满足 \(Tv\in\mathbb Z,\ Tv\ne nwv\) 的向量。
