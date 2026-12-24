# 归一化矩和单位区间积分能否分别指定

设 \(d\ge1\)，\(D_d\) 为[矩的精确公分母](gamma_cm_dickman_zh.md)，\(L=\mathrm{lcm}(1,\ldots,d+1)\)，并记
\[
 B(P)=\sum_k[x^k]P\,m_k,\qquad A(P)=\int_0^1P(x)dx.
\]
则对次数至多 d 的整数多项式，输出恰填满
\[
 (B(P),A(P))\in D_d^{-1}\mathbb Z\times L^{-1}\mathbb Z.
\]

证明用算子 \(TQ=xQ'(x)+Q(x)-Q(x+1)\)。由矩递推 \(B(TQ)=0\)，且
\[
 A(Tx^j)=1-(2^{j+1}-1)/(j+1).
\]
当 \(j=1\) 时给出 \(-1/2\)，而 \(j+1=p^k\) 时分子模 p 非零，因为 \(2^{p^k}\equiv2\bmod p\)。因此在 B 为零时 A 已取遍 \(L^{-1}\mathbb Z\)。另一方面 \(B(1)=1\)，公分母最小性说明 B 的像为 \(D_d^{-1}\mathbb Z\)。两个坐标可以分别调整。

整数核内 \(T\mathbb Z[x]_{\le d}\) 的指数为 \(d!/D_d\)。因为常数 1 连同 \(Tx^j\ (1\le j\le d)\) 组成的三角阵行列式为 \(d!\)，而 1 在 B 的像中生成指数为 \(D_d\) 的子群。此指数的对数仅为 \(O(d)\)，用 Legendre 阶乘公式时奇素数只剩二次及以上的幂，另加 2 的贡献。

## 同号条件的绝对代价

对次数恰为 \(2n\) 且 \([1,\infty)\) 非负的整数多项式，必有
\[
 \log\big(e^\gamma B(P)-A(P)\big)
 \ge 2n\log n-2n\log\log n-2n-o(n).
\]
用[正多项式估计](gamma_cm_dickmanrate_zh.md) 中 \(P(1+x)=U(x)^2+xV(x)^2\)。U 的首项绝对值至少 1。仍取 \(\lambda=(1+\epsilon)\log n\)。在 \(L_n(\lambda x)\) 的展开系数绝对值至少 \(n!/\lambda^n\)，所以尾积分至少是 \((n!)^2/\lambda^{2n+1}\) 乘一个只依赖 \(\epsilon\) 的正常数。Stirling 公式后令 \(\epsilon\to0\) 得证。

这说明指定小的两个有理坐标会排除高次数的同号整数表示。即使指定的比值允许同号实多项式表示，将多项式整化所需的放大倍数也要单独控制。

