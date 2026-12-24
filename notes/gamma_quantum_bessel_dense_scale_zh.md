# 伸缩参数的 Taylor 系数

取整数权重 \(w_j\)，设 \(b=\sum w_j\ne0,\ \sum w_j\log j=0,\ a=\sum w_j h_j\)。在右半平面上取
\[
 E(s)=\sum_j w_j\big(\log(sj)-\psi(sj)-1/(2sj)\big).
\]
于是 \(E(1)=b\gamma-a\)。写 \(m_r=\sum w_jj^r\)。对 \(r\ge1\) 有
\[
 [u^r]E(1+u)=(-1)^r\left(
 m_r\zeta(r+1)-\sum_jw_jj^r H_{j-1}^{(r+1)}
 -\tfrac12\sum_j w_j/j-b/r\right).
\]
这由对数级数与 polygamma 级数直接得到。这里 \(H_i^{(k)}=\sum_{l=1}^i l^{-k}\)。

因此正阶 Taylor 系数中没有 \(\gamma\)。所有充分大的 \(r\) 均有 \(m_r\ne0\)，因为最大非零下标支配指数和。若采用 [OpenAI 的奇数 zeta 值预印本主定理](https://github.com/openai/math/blob/main/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/build/main.tex#L111-L113)，则所有充分高的偶数阶 Taylor 系数在 \(\overline{\mathbb Q}(\gamma,\pi)\) 上代数独立。这里若 \(\gamma\) 代数依赖于全部奇数 zeta 值与 \(\pi\)，它只依赖其中有限个，故可将这些低阶项排除。

在有理数 \(s>0\) 的整数倍构成的特殊点，最简单的是正整数 \(n\)，此时
\[
 E(n)=b\log n+b\gamma-\sum_jw_j h_{nj}.
\]
若 \(E(1)=0\)，则所有 \(n\ge2\) 的 \(E(n)\) 均超越，并不直接违反解析延拓。特别地，
\[
 E(s)-E(1)=b\log s-\sum_j w_j\left(
 \psi(sj)-\psi(j)+\frac{1/s-1}{2j}\right)
\]
在所有正整数点均只含对数和有理数。真正确定常数的附加条件是 \(E(s)\to0\) 当 \(s\to+\infty\)。任何有限的正阶 Taylor 系数与各点差值都保持在加常数的变换下不变。
