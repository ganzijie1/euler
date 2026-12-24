# 每个长截断的分母下界及对短支撑的限制

对[有限同余](gamma_gregory_digit_zh.md)中的非零整系数 C，设 \(B=\sum_b |c_b|,\ M=\deg C+1,\ s=\#\{b:c_b\ne0\}\)。对固定 C，无需舍弃任何充分大的 n，有
\[
 \log\operatorname{den}(S_{n+1})\ge \tfrac13 n\log n-O_C(n).
\]

事实上取 \(1\le K\le n^{1/3}\)。对 \(p>n/(K+1),\ p\le n\)，令 \(k=\lfloor n/p\rfloor\)，于是 \(1\le k\le K<p-1\)。若发生进位，则 p 整除某个 \(n+i,\ 1\le i\le K+1\)。其他情况下只要 \(p\nmid M_k\)，分母就被 \(p^{k+1}\) 整除。故由素数的 Mertens 估计有
\[
 \log\operatorname{den}(S_{n+1})
 \ge n\log(K+1)-O(n+K^2\log(n+2)+K^2\log B+K^3\log M)
 -\sum_{\substack{k\le K\\ M_k=0}}(k+1)
 \sum_{n/(k+1)<p\le n/k}\log p .
\]
这里进位损失至多 \((K+1)\sum_{i\le K+1}\log(n+i)\)。对非零矩损失至多 \(\sum_{k\le K}(k+1)\log(BM^k)\)。固定 C 时非零项数 s 固定，至多有 \(s-1\) 个正整数零矩，由广义 Vandermonde 行列式可知。每个零矩损失 \(O(n)\)，取 \(K=\lfloor n^{1/3}\rfloor\) 即得。

## 随长度变化的多项式

仅保留 \(\lceil K/2\rceil\le k\le K\)。若 \(K\to\infty\)，由素数定理，这一段在无损时至少贡献 \(c n\)（绝对常数 c 为正），因为素数区间上下端渐近为 \(n/K\) 和 \(2n/K\)。每个零矩损失至多 \(O(n\log n/K)\)，由区间长度直接得出。因此
\[
 \log\operatorname{den}(S_{n+1})\ge c n-
 O(K^2\log n+K^2\log B+K^3\log M+s n\log n/K).
\]
若 \(M\le n^{1/3-\epsilon}\)，且 \(\log B=O(M\log n)\)，令 \(K=\lfloor n^{1/3-\epsilon/2}\rfloor\)（取 \(0<\epsilon<1/3\)），则右侧至少为 \(c n/2\)。更精确地，若 \(M^3\log^4 n=o(n)\)，可取 \(K=\lfloor A M\log n\rfloor\)，A 取充分大的固定常数，仍得 \(\gg n\) 下界。

## 显式伸缩权重的全部截断长度

以[有符号余项](gamma_ein_scale_signed_zh.md)中的最小质量整数权重 \(c=Dw\) 为例，其中 \(M=2d,\ \|w-v\|_1=o(1)\)。令
\(b_N=\operatorname{den}(S_N(c))\)，其中 S 使用整数权重。对一切 \(N\ge2d\)，一致有
\[
 b_N|D\gamma+S_N(c)|\longrightarrow\infty .
\]
事实上当 \(N\le d^4\) 时，只用 \(b_N\ge1\) 和 \(\log D\sim d\log d/2\)，有符号余项的下界已趋于无穷。当 \(N>d^4\) 时 \(\log B=O(d\log d)\)，上节得 \(\log b_N\gg N\)。而有符号余项大小为 \(\asymp D d h_d/(N\log^2 N)\)。两段合并即得。这里仅考虑直接将截断和清分母，不涉及把最终两个整数系数再约去共同因子。
