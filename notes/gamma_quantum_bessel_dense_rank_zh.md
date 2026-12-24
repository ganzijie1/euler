# 有符号积分矩的对数秩

沿用[有符号积分](gamma_quantum_bessel_dense_signed_zh.md)的 \(J_r\)。令 \(S=\{j:w_j\ne0\},\ s=|S|\)，假设 \(b=\sum w_j\ne0,\ \sum w_j\log j=0\)。设
\[
 V=(v_p(j))_{j\in S,\ p\le M},\qquad R=\operatorname{rank}_{\mathbb Q}V .
\]
则有精确域等式
\[
 \mathbb Q(J_0,\ldots,J_{s-1})=
 \mathbb Q(\gamma,\log j:j\in S).
\]
确实对 \(r\ge0\) 用多项式除法和 Binet 公式得
\[
 M^{2r}J_r=\sum_{j\in S}w_j
 \left[(-j^2)^r(\gamma+\log j-h_j)
 +\sum_{l=0}^{r-1}(-j^2)^l\frac{|B_{2(r-l)}|}{2(r-l)}\right].
\]
因为 \(J_0=b\gamma-\sum w_jh_j\)，先恢复 \(\gamma\)，再以 Vandermonde 矩阵恢复每个 \(\log j\)。\(B_k\) 为 Bernoulli 数。

若使用 [OpenAI 的 Schanuel 预印本](https://github.com/openai/math/blob/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex) 中的不等式，以上域的超越次数至少为 \(R\)，至多为 \(R+1\)。理由是可选 \(R\) 个有理线性独立的实对数，指数都是整数。在 \(\gamma\) 有理的假设下超越次数恰为 \(R\)，因此高阶积分矩具有很大秩与零阶矩为零可以同时成立。

## 当支撑含有至少 \(d+1\) 项时

若 \(M\sim\eta d\log d\)，则
\[
 R\ge \exp\left((1-o(1))\frac{\log M\,\log\log\log M}{\log\log M}\right).
\]
选 \(R\) 个独立的列，把每个 \(j\) 映到仅含这些素数的部分。此映射在 \(S\) 上单射，因为其他赋值是所选列的线性组合。将这些素数按大小替换为前 \(R\) 个素数不会增大乘积。因此至多有 \(\Psi(M,p_R)\) 个可能值，记 \(\Psi(M,y)\) 为不超过 \(M\) 的 \(y\) 光滑数个数。

写 \(L=\log M,\ l=\log L\)，任取 \(0<\kappa<1\)，令 \(y=\exp(\kappa L\log l/l)\)，取 \(\theta=(1+\delta)l/L\) 使 \(\kappa(1+\delta)<1\)。和[小素因子部分](gamma_quantum_bessel_dense_zh.md)相同，写 \(u(j)\) 为 \(j\) 的 \(y\) 光滑部分，得
\[
 \log\left(\frac1M\sum_{j\le M}u(j)^\theta\right)
 \le O\left(\theta\sum_{p\le y}\frac{\log p}{p^{1-\theta}}\right)
 =O(y^\theta)=o(l).
\]
最后的求和由 Chebyshev 上界及分部求和得到。对 \(j>M/L^2\) 的光滑数有 \(u(j)=j\)，故 \(\Psi(M,y)\le M/L^2+M\exp(-(1+\delta)l+o(l))=o(d)\)。于是 \(p_R>y\)，由素数定理得断言。

## 连续零矩的限制

若 \(J_0,\ldots,J_{k-1}\) 全部等于零，则 \(J_0=0\) 使 \(\gamma\) 有理。其余等式中出现的对数的有理线性组合都必须为零，因为非零有理数的指数不可能是代数数。故对每个素数 \(p\) 和每个 \(0\le r<k\) 都有
\[
 \sum_{j\in S}v_p(j) w_j j^{2r}=0 .
\]
若某素数出现在支撑内，它至少整除 \(k+1\) 个支撑下标，否则 Vandermonde 矩阵使各项全为零。取支撑内最大素数即得
\[
 k\le M\exp\left(-(1-o(1))\frac{\log M\,\log\log\log M}{\log\log M}\right).
\]
此处不需要 Schanuel 不等式。此界仍允许 \(k=1\)。
