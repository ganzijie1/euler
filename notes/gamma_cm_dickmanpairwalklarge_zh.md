# 大于截断阶的素数看到什么

对[局部指数乘积](gamma_cm_dickmanpairwalkproduct_zh.md)，仍写 \(c=A/D\) 最简。固定 \(1<c<2\) 后，令
\[
 C_D=\frac D{\varphi(D)}\sum_{\substack{1\le j<D\\(j,D)=1}}\frac1j-1 .
\]
则有
\[
 \log\prod_{p>n}p^{d_p(n)}=C_D n+o(n).
\]

事实上对 \(p>n+2\)，由[任意阶公式](gamma_cm_dickmanpairwalkindex_zh.md)，\(s=0,t=n\)，指数为 1 恰当某个 \(1\le k\le n\) 满足 \(p\mid A+Dk\)。此时 \(A+Dk=jp\)，对充分大 n，必有 \(1\le j<D\)，且 \(jp\equiv A\bmod D\)。同一 p 只会被一个 j 计入。反向取
\[
 n+2<p\le(A+Dn)/j,\qquad p\equiv Aj^{-1}\bmod D,
\]
便得到该因子。用[固定模数的算术级数素数定理](https://pub.math.leidenuniv.nl/~evertsejh/ant20-6.pdf)对 \(\log p\) 求和即得结论，端点例外只贡献 \(O(\log n)\)。

[筛选闭路](gamma_cm_dickmanpairwalksieve_zh.md)还可要求禁用区间为 \(n^\epsilon<p\le A+Dn+2\)。因为固定 D 时筛素数倒数和仍有界，原先插值节点仍可用。故在这个加强条件下，
\[
 \log R\ge (1-\epsilon)n\log n+(\gamma+C_D)n+o(n).
\]
对于 \(q=a/b\) 最简时，\(c=2b/(3b-2a)\)，故 \(D=(3b-2a)/\gcd(2b,3b-2a)\)。该项看到了候选值的算术信息，但对每个固定分母依然是线性量级。

