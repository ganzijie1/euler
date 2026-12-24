# 原节点的有理修正有多大的约分空间

取 \(B=\operatorname{lcm}(1,\ldots,2n)\)，\(A=\prod_{j=1}^n(1+j/B)^{c_j}\)，其中 \(c_j\) 为任意整数。令 \(M=\sum|c_j|\)，\(C=\sum c_j\)，以 \(h\) 表示有理数约分后的分子分母绝对值较大者的自然对数。则一致地有
\[
 (1-o(1))n M\le h(A)\le (2+o(1))nM .
\]
尤其，若 \(\log(A P_n)\to b\)，则 \(h(A)\ge (|b-\gamma|-o(1))B\)。这里 \(P_n\) 是[原始对称乘积](gamma_fredholm_centered_zh.md)。

## 证明

令 \(N_j=B/j+1\)。事实上 \(1\le j\le2n\) 中的 \(N_j\) 两两互素。若 \(p\mid N_j,N_k\) 且 \(j<k\)，则 \(p\mid k-j\)，故 \(p\le2n\)。写 \(p^e\Vert B\)，由 \(B/j\equiv B/k\equiv-1\bmod p\) 知 \(p^e\mid j,k\)，并且 \(j/p^e\equiv k/p^e\bmod p\)。这迫使 \(p^{e+1}\mid k-j\)，与 \(k-j<2n<p^{e+1}\) 矛盾。

设
\[
 S=\sum_{n<p\le2n}\log p,\qquad
 \|x\|_f=\sum_p |v_p(x)|\log p,\qquad
 A_0=B^{-C}\prod_{j=1}^n N_j^{c_j}.
\]
每个 \(n<p\le2n\) 都不整除任何 \(N_j\)，因为 \(j\le n\)。在这些素数处，\(A_0\) 对范数的贡献为 \(|C|S\)。在其余素数处，由两两互素和反三角不等式，贡献至少为
\[
 \sum_j|c_j|\log N_j-|C|(\log B-S).
\]
由 \(A=A_0\prod j^{c_j}\) 及 \(2h(A)\ge\|A\|_f\)，得到显式估计
\[
 2h(A)\ge M(\log B-2\log n)+|C|(2S-\log B).
\]
由素数定理 \(S=n+o(n),\ \log B=2n+o(n)\)，即得下界。上界用每个因子的高度至多为 \(\log(B+n)\)。最后由 \(|\log A|\le M n/B\) 可得对给定目标的必要条件。

这里限制有理修正只用原来 \(1,\ldots,n\) 的正节点。[允许使用更多节点](gamma_fredholm_centered_rational_zh.md)时不能直接引用这个下界。
