# 欧拉常数矩阵对角平移后的高度分布

令 \(A,B\) 如[移位矩阵](gamma_gompertz_gamma_spectrum_zh.md)，\(L=\operatorname{lcm}(1,\ldots,2n+2k)\)。对 \(0\le t\le n^3\) 的整数，取
\[
 F_t(X)=\det(LA+tI-X LB),\qquad f_t=F_t/\operatorname{cont}F_t .
\]
这些本原多项式全部保留前篇的误差分布。对任意固定 \(\epsilon>0\)，除 \(O_\epsilon(n^2)\) 个参数外，
\[
 (1-\epsilon)n^2\log n\le\log H(f_t)\le n^2\log n+O(n^2).
\]

## 正定性对小扰动的稳定性

写 \(P=x^kS\)，令 \(v\) 为 \(S\) 的幂基系数向量。用平移 Laguerre 展开并在 \(|z|=1\) 取值，有
\[
 \|v\|^2\le\max_{|z|=1}|S(z)|^2
 \le n e^{4+4\sqrt{5n}}\int_4^\infty S(x)^2e^{-x}dx .
\]
这里 \(|L_j(z-4)|\le e^{2\sqrt{5j}}\)。故
\[
 \frac{\|v\|^2}{v^t Bv}
 \le n e^{5+4\sqrt{5n}}4^{-2k}\le e^{-13\sqrt n}
\]
对充分大 \(n\) 成立。于是所有 Rayleigh 商的改变量均为 \(o(e^{-9\sqrt n})\)，结论由极小极大原理得出。

## 首项与常数项

记 \(D=\det(LB)\)。由标准 Laguerre 范数比较，\(\log D=n^2\log n+O(n^2)\)。具体地，下界用上面的 \([4,\infty)\) 平移基估计，幺模平移不改变行列式。上界用 Hadamard 不等式与 \(Q_j\le j!e^{2\sqrt j}\)，以及 \(k=O(\sqrt n)\)。所有根一致有界，所以 \(\log H(F_t)=\log D+O(n)\)。

令 \(U(t)=\det(LA+tI)\)，它是首一整系数多项式。公因子整除 \(\gcd(U(t),D)\)。对 \(p^b\parallel D\)，在代数闭包内分解 \(U\)。对任意一根 \(\alpha\)，满足 \(v_p(t-\alpha)\ge s>0\) 的整数 \(t\) 至多占一个模 \(p^{\lceil s\rceil}\) 的剩余类。记 \(T=n^3+1\)。将 \(s\) 从 0 积分到 \(b\)，对全部根求和，得
\[
 \sum_{t=0}^{T-1}\min(v_p(U(t)),b)\le n(T/(p-1)+b).
\]
故
\[
 \sum_t\log\operatorname{cont} F_t
 \le nT\sum_{p\mid D}\frac{\log p}{p-1}+n\log D=O(nT\log n).
\]
最后的素数和在 \(n^3\) 处切开，小素数用 Mertens 估计，大素数用 \(\log D/(n^3-1)\)。这直接给出所需例外数。此平均估计仍允许 \(t=0\) 例外。
