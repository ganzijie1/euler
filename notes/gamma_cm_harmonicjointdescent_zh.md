# 一个多项式同时缩减多个分母

取任意非空整数集合 \(\mathcal B\subset[X,cX]\)，c 固定，令 \(m=|\mathcal B|\)，\(B_b=2b^2\)。设起点整系数多项式 P 的次数 \(N\le X^A\)，无常数项。对 \(R\ge1\)，可以找到次数至多 \(2N\) 的整系数 \(\widetilde P\)，保持质量与对数和，并满足
\[
 \|\widetilde P-P\|\le e^{-R},\qquad
 \log\operatorname{lcm}_{b\in\mathcal B}
 \operatorname{den}(Z_b(\widetilde P))
 \ll_{A,c} X^2(R+mX^2).
\]

## 分开不同的伸缩

按[素数幂递降](gamma_cm_harmonicdescent_zh.md)的方法，取 \(J=\lceil C(R+mX^2)\rceil\)，略去 \(p\le 2c^2X^2\)。在 \(j>J\) 的同一步，所有区间
\[
 (B_b(j-1),B_b j]\quad(b\in\mathcal B)
\]
互不相交，因为相邻平方差至少 \(2X\)。最大的右端除以最小的左端不超过 \(2c^2\)，因此同一个 p 的不同幂也不会分属两个区间。所有局部条件均对应不同素数，可同时求解。对每个固定 b 逐步保持的整除性与单个参数时完全相同。

## 每步的成本

以下给出所需的初等筛估计。任意连续 H 个正整数中，大于 H 的素数至多 \(O(H/\log H)\) 个。取 \(z=\lfloor H^{1/8}\rfloor\)，令
\[
 G=\sum_{r\le z}\frac{\mu(r)^2}{\varphi(r)},\quad
 y_r=\frac{\mu(r)}{G\varphi(r)},\quad
 \lambda_d=d\sum_{d\mid r,\ r\le z}\mu(r/d)y_r .
\]
这里 \(\mu,\varphi\) 为 Möbius 函数和 Euler 函数。由平方自由数的正下密度 \(G\gg\log z\)，密度下界可直接用 \(\sum_{j\ge2}1/j^2<1\) 得到。由反演，\(\lambda_1=1,\ \sum_{r\mid d,\ d\le z}\lambda_d/d=y_r\)，且 \(|\lambda_d|\le z\)。故在所给区间求和有
\[
 \sum_n\left(\sum_{d\mid n,\ d\le z}\lambda_d\right)^2
 =H\sum_{r\le z}\varphi(r)y_r^2+O(z^4)=H/G+O(z^4).
\]
主项由 \(\gcd(d,e)=\sum_{r\mid d,e}\varphi(r)\) 展开，左边逐项覆盖要计的素数。

取 \(H=B_b\)。区间中一次幂的素数对数和为 \(O_{A,c}(X^2)\)。对高次幂，每个固定指数 \(e\ge2\) 对应的底数个数至多 \(1+H^{1/e}\)，指数至多 \(O_{A,c}(\log X)\)，贡献 \(O_{A,c}(X\log^2 X)\)。每步系数的对数因而至多 \(O_{A,c}(mX^2)\)。结合 \(\|U_j\|\ll2^{-j}\)，取充分大的 C 得范数界。

最后所有大素数部分都整除 \(\operatorname{lcm}(1,\ldots,\lceil 2c^2 X^2 J\rceil)\)。小素数共有 \(O_c(X^2/\log X)\) 个，每个最多贡献 \(O_{A,c}(\log X)\) 的对数，得到结论。

## 与实数逼近合并

对固定 \(\lambda>0\)，在[插值构造](gamma_cm_harmoniccheb_zh.md)中先取 \(\lambda+1\)，再取 \(R=(\lambda+1)X\) 做递降。于是对 \([X,2X]\) 内全部素数，误差均至多 \(e^{-\lambda X}\)，共同分母对数至多 \(O_\lambda(X^5/\log X)\)。只取一个参数时上界为 \(O_\lambda(X^4)\)。

还可保留精度 K 的网格同余。若起点已有该同余，要求每个改变量的系数额外被 \(\prod_{X\le q\le2X,\ q\ {\rm prime}}q^{K+\lceil A\rceil+6}\) 整除。这些素数被递降法略去，与原模数互素，且额外指数足以吸收所有调和数和缩放分母。此时将 J 增加 \(O_{A,c}((K+1)X)\) 即可。
