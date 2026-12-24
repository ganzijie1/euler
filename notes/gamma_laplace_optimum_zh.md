# 固定有理微分时，两侧分母指数的下确界

沿用[局部速率](gamma_laplace_rates_zh.md)，令 \(L'(x)\in\mathbb Q(x)\)，\(L(0)=0,\ L'(0)=1\)，\(f=L^{-1},\ g=e^L-1\)。取
\[
 \rho(L)=\liminf_{m\to\infty}\frac{\max(\log d_m(f),\log d_m(g))}{m\log m}.
\]
则每个这样的 \(L\) 都有 \(\rho(L)>1/2\)，而所有 \(L\) 的下确界为 \(1/2\)。

## 严格下界

若微分没有留数，按[恰当微分情形](gamma_laplace_rational_form_zh.md)得 \(\rho=1\)。若有 \(r\ge1\) 个有限极点的留数非零，在固定数域内作部分分式积分可写成
\[
 L(x)=U(x)-\sum_{j=1}^r b_j\log(1-a_j x)
\]
其中 \(U\) 有理，\(a_j\) 互异非零，\(b_j\ne0\)。在全部充分大的素数处，取上方任一素理想约化。由 \(c_n=n[x^n]L\)，得
\[
 c_{ip}\equiv\sum_{j=1}^r b_j(a_j^p)^i .
\]
\(i=1,\ldots,r\) 的 Vandermonde 矩阵可逆。故首个非零下标至多为 \(r\)。令 \(A_m=\sum_{p\le m,\ c_p\not\equiv0}\log p/p\)，去掉有限坏素数。按局部速率，前一侧在这些素数有 \(k=1\)，后一侧在其余素数有 \(k=1\)。因此
\[
 \log d_m(f)\ge m\big(A_m+(\log m-A_m)/r\big)-O_L(m),\qquad
 \log d_m(g)\ge m(\log m-A_m)-O_L(m).
\]
取两个下界最大值，对 \(A_m\) 优化给出 \(\rho(L)\ge r/(2r-1)\)。此处仅需 \(\sum_{p\le m}(\log p)/p=\log m+O(1)\)。

## 显式逼近

给定 \(K\ge2\)，令 \(\chi(n)=\sin(\pi n/2)\)。取
\[
 B_K(x)=\sum_{d=1}^K b_d\arctan(x^d),\qquad
 L_K(x)=\frac{-\log(1-x)+B_K(x)}2.
\]
递归选择 \(b_d\in\mathbb Q\)，使 \(u_i=\sum_{d\mid i}d b_d\chi(i/d)\) 在 \(1\le i<K\) 均为 1，在 \(i=K\) 为 0。可行性来自对角元 \(i\chi(1)=i\)。对充分大的 \(p\)，有 \(c_{ip}=(1+\chi(p)u_i)/2,\ 1\le i\le K\)。

若 \(p\equiv1\bmod4\)，则 \(f\) 侧 \(k=1\)，而 \(g\) 侧在 \(\mathbb Z_p\) 上整，因反正切可用 \(\sqrt{-1}\in\mathbb Z_p\) 和两个对数表达。若 \(p\equiv3\bmod4\)，则 \(f\) 侧 \(k=K\)，\(g\) 侧 \(k=1\)。对有限个坏素数，由有理微分的分母界，总贡献为 \(O_K(m)\)。故
\[
 \rho(L_K)=\tfrac12+\frac1{2K}.
\]
这里不需要假设 \(L_K\) 给出整数形式群。本结果限定于对给定的有理微分先取 \(m\) 的极限，不含 \(K\) 随 \(m\) 增长的统一断言。

