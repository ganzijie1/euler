# 频率之间的协方差

采用[奇特征的扭曲平均](gamma_cm_dirichletzero_zh.md)。写 \(X_k=1-\partial_u A_{p,k}\)。对 \(1\le k,l\le K\le p^{1/8}\) 有
\[
 p\,\mathbb E[X_kX_l]=\frac{\pi^2}3\gcd(k,l)^2+O(K^2\sqrt{K/p}).
\]

把 \(ku^{-1},lu^{-1}\) 用绝对值小于 \(p/2\) 的非零代表 \(r,s\) 表示，则 \(lr\equiv ks\bmod p\)，每个满足条件的配对各出现一次。单项由余切公式至多为 \(Ckl/|rs|\)。取 \(R=\lfloor p/(4K)\rfloor\)，在 \(|r|>R\) 或 \(|s|>R\) 的部分，用 Cauchy 不等式和排列性质得到总和 \(O(K^2/\sqrt R)\)。余下部分有 \(lr=ks\)，即 \(r=kn/g,\ s=ln/g,\ g=\gcd(k,l)\)。用
\[
 \tan(\pi k/p)\cot(\pi r/p)
 =\frac{k}r(1+O((k^2+r^2)/p^2))
\]
及第二因子的同一展开，误差总和为 \(O(K^4/p^2+K^2 R/p^2)\)，因为 \(|r/s|=k/l\)。主项是 \(g^2/n^2\)，补齐全部非零整数的代价为 \(O(g K/R)\)。最后计入因子 \(p/(p-1)\)，即得结论。

令 \(J_2(d)=d^2\prod_{\ell\mid d,\ \ell\text{ 素}}(1-\ell^{-2})\)。则
\[
 \sum_{k,l\le K}c_k\bar c_l\gcd(k,l)^2
 =\sum_{d\le K}J_2(d)|U_d|^2,\qquad U_d=\sum_{d\mid k}c_k .
\]
这里求和只取 \(k\le K\)。此式至少为 \(c\sum|c_k|^2\)，因为 \(c_k=\sum_{k\mid d}\mu(d/k)U_d\)，从 \((dU_d)\) 到 \((c_k)\) 的矩阵元平方和至多 \(\sum_{d\ge1}\tau(d)/d^2<\infty\)。误差矩阵算子范数 \(O(K^{7/2}/\sqrt p)=o(1)\)，故一致有
\[
 \left\|\sum c_kX_k\right\|_2^2\asymp p^{-1}\sum d^2 |U_d|^2 .
\]

## 固定有限频率

固定 \(K\)，若 \(Z_p=\sum c_k(p) A_{p,k}\) 的系数为有理数，导数在 \(L^2\) 中收敛，则 \(\sum c_k(p)\to h\) 且 \(\sum|c_k(p)|^2=o(p)\)。这是因为不同素数的中心化项正交，收敛要求其范数趋于零。反向也成立。此时
\[
 Z_p=h\gamma+\sum c_k(p)\log k+o(1).
\]
若系数固定且 \(h\ne0\)，则 \(Z_p\to0\) 将推出 \(e^\gamma\) 为代数数，由 Hermite–Lindemann 得 \(\gamma\) 超越。若只固定频率而允许系数变化，仍可取 \(K=2,\ c_2(p)=-\lfloor(\log p)(H_{\lfloor\log p\rfloor}-\log\lfloor\log p\rfloor)/\log2\rfloor/\lfloor\log p\rfloor,\ c_1(p)=1-c_2(p)\)，此时 \(Z_p\to0\)，导数均方趋于 1。
