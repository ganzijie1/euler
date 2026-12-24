# 伯努利权重强制的完整剩余类

设 \(M\ge4\) 为二次幂，\(a=M/4,\ b\ge2(a+N),\ D=\operatorname{lcm}(1,\ldots,2N+1)\)。整数权重满足
\[
 \sum_{n=a}^b W_n P(n)=D\mathcal B(P(-MX(X+1)))\qquad(\deg P\le N).
\]
对[网格指数公式](gamma_dwork_logisticpowers_zh.md)中 \(e_p>0\) 的素数，记 \(m_p=p^s\)。则有
\[
 A_p=\sum_n W_n v_p(n/M)\equiv 2D\sum_{i=1}^s p^{-i}\pmod{p^{e_p}} .
\]
这里 \(p\ge3\)，因为 \(m_2>b/2>N+1\)。且 \(v_p(D)=s\)，右边是 p 单位。

## 证明

令 \(H(x)=\sum_{i=1}^s1_{p^i\mid x}\)。以前篇的 Newton 展开在 1 处截断至 N 得到 U，在所有整数上 \(U\equiv H\bmod p^{e_p}\)。对非正整数可取收敛于它的正整数序列，使用 H 的周期和 U 的 p 进连续性。由于相邻整数互素，
\[
 U(-MX(X+1))\equiv U(X)+U(X+1)\pmod{p^{e_p}}.
\]
两边次数至多 \(2N\)，故由逐项差分和 \(\mathcal B\binom Xj=(-1)^j/(j+1)\) 可将同余通过 \(D\mathcal B\)。

只需验证 \(D\mathcal B(U(X+c))\equiv D\sum_{i=1}^s p^{-i}\) 对 \(c=0,1\) 成立。在 \(X=0,\ldots,p^h-1\) 上取平均，\(h\ge s\) 时 H 的平均恰为右边所需之和。基函数 \(\binom{X+c-1}j\) 的平均赋值至少为 \(-\lfloor\log_p(j+1)\rfloor\)，由平移展开和 \(\binom{p^h}{i+1}/p^h=\binom{p^h-1}i/(i+1)\) 可见。平均在 p 进极限下给出 \(\mathcal B\)。

对 \(j>N\)，Newton 系数赋值至少为 \(e_p\)。若 \(j+1\ge p^{s+r}, r\ge1\)，前篇的次数公式给出赋值至少为
\[
 \left\lceil\frac{j+1-m_p}{\varphi(m_p)}\right\rceil\ge p(1+\cdots+p^{r-1})\ge e_p+r.
\]
最后一步用了 \(2(N+1)\le b<pm_p\)，从而 \(e_p\le p-1\)。故尾项乘 D 后对每个有限平均的贡献均被 \(p^{e_p}\) 整除。这里 \(c=0,X=0\) 处用无限级数，它由同一估计收敛并由连续性等于 H。取极限即证。

## 次数

由[有理幂判据](gamma_dwork_logisticradical_zh.md)，\(\prod_{e_p>0}m_p\) 整除 \(C_0\) 的次数。在 \(K^2\ge3N\) 时，前篇同构允许同时把所有非例外指数置零，所以仅考虑权重的矩方程时，最小次数恰为
\[
 \prod_{\sqrt b<p\le N+1}p .
\]
这里 \(A_2\) 中的常量平移不妨碍任意调节。特别地，当 \(b=o(N^2)\) 时，光是 \(\sqrt b<p\le N+1\) 的部分就给出 \(\exp((1+o(1))N)\) 的下界，无需同构假设。高次整除改变可取的整数指数，却不会再把这些素数在代数次数中的次数提高到 1 以上。
