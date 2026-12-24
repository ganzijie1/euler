# 全部频率的均方极值

把[此前的极值问题](gamma_cm_dirichletenergy_zh.md)中的 \(k\) 放宽为 \(1\le k\le(p-1)/2\)。结论变为
\[
 \inf_{Z_p\to0}\liminf p\operatorname{Var}(\partial_u Z_p)
 = 2(1+\gamma^2/T),\qquad
 T=\sum_{n\ge1}\Lambda(n)^2/n^2 .
\]
仍要求有理系数的和为 1。导子沿用[条件性定义](gamma_cm_dirichlet_zh.md)。

## 分离奇偶特征

记 \(U_\chi=L'(1,\chi)/L(1,\chi)\)。采用[素数模非主特征的二次矩公式](https://arxiv.org/pdf/1803.00495#page=2)，全体非主特征的 \(|U_\chi|^2\) 平均值趋于 \(T\)。以下证明每种奇偶性分别也如此。

在任一奇偶性下对非主特征取平均 \(\mathbb E_p\)。固定正整数 \(a\)，则
\[
 \lim_p\mathbb E_p U_\chi\overline{\chi(a)}=-\Lambda(a)/a.
\]
确实，令 \(P_y=\prod_{\ell\le y}\ell\) 为素数之积，
\(M_y=\sum_{d\mid P_y}\mu(d)\chi(d)/d\)。对固定 \(y\)，由正交性
\[
 \lim_p\mathbb E_p |L(1,\chi)M_y-1|^2
 =\sum_{n>1,(n,P_y)=1}n^{-2}.
\]
这里可先用固定长度截断逼近 \(L(1,\chi)\)。从长度 \(R\) 到 \(p-1\) 的余和均方为 \(O(1/R)\)，用全部特征的正交性即可。从 \(p\) 开始按长度 \(p\) 的整块求和，在块 \(jp\) 内减去 \(1/(jp)\)，各系数至多 \(1/(j^2p)\)，块的均方根为 \(O(1/(j^2\sqrt p))\)，可求和。对 \(L'(1,\chi)\) 同理，各块仅多 \(O(\log((j+1)p))\) 因子。固定长度再令 \(p\to\infty\) 后，同奇偶性下的不同固定正整数指标正交，去掉主特征不影响极限。

于是用 Cauchy 不等式和已有二次矩上界，可将 \(U_\chi\) 在所求平均中替换成 \(L'(1,\chi)M_y\)，代价在 \(y\to\infty\) 时趋零。后者的第 \(a\) 项在 \(y\ge a\) 时为
\(-\sum_{d\mid a}\mu(d)\log(a/d)/a=-\Lambda(a)/a\)。这就证明了公式。投影到有限个指标并让其数目增加，得到两种奇偶性下二次矩下极限均至少为 \(T\)，结合总平均即得收敛。特别地在奇特征上，均值趋于零，方差趋于 \(T\)。

## 全部扭曲的自由度

令 \(n=(p-1)/2\)。奇特征向量 \((\overline{\chi(k)})_\chi\) 对 \(k=1,\ldots,n\) 构成基，乘上非零的 \(L(1,\chi)\) 并按列归一化仍为基。故实系数仿射组合恰好对应满足 \(\alpha_{\bar\chi}=\bar\alpha_\chi,\ \sum\alpha_\chi=1\) 的全部向量。于是
\[
 Z_p=\gamma-\sum\alpha_\chi U_\chi,\qquad
 \operatorname{Var}(\partial_u Z_p)=\sum|\alpha_\chi|^2.
\]
设 \(\mu_p,\sigma_p^2\) 为奇特征上的均值和方差。由正交投影
\[
 n\sum|\alpha_\chi|^2\ge 1+|\gamma-Z_p-\mu_p|^2/\sigma_p^2 .
\]
实系数下指定 \(Z_p=0\) 可取等，取
\(n\alpha_\chi=1+(\gamma-\mu_p)\overline{(U_\chi-\mu_p)}/\sigma_p^2\)。
此处只在系数向量空间计算极值，不对这些实系数施加导子。对每个 \(p\) 用有理仿射组合任意逼近，使实值和归一化二次型的误差都小于 \(1/p\)。由 \(p/n\to2\) 得结论。
