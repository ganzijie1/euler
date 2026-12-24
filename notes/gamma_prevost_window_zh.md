# 四分之三窗口的两个整数投影

沿用[Prévost 变动平移](gamma_prevost_rate_zh.md)的记号。取 \(N\) 充分大，\(u=\lceil3N/4\rceil,\ D_N=\operatorname{lcm}(u+1,\ldots,N)\)。令
\[
 \lambda=1.32,\quad c=0.313,\quad
 I_N=\{(n,m):u\le n\le N,\ 0<m<n,\ n\eta(m/n)\ge\lambda N\}.
\]
因为 \((3/4)\,2\log(1+\sqrt2)>1.32\)，所有阶数都有可取的平移。对整数向量 \(z\) 施加每个素数的对数系数均为零。投影为
\[
 S=\sum z_{n,m},\qquad T=D_N\sum z_{n,m}(H_n-H_u).
\]
若 \(\|z\|_1\le e^{cN}\)，则
\[
 |S|\le e^{cN},\qquad
 |S\gamma-A|\le e^{-(\lambda-c)N},\quad A=2SH_u+2T/D_N .
\]
因此若无穷多个 \(N\) 能各找到两组这样的解且 \((S,T)\) 不共线，便有 \(\gamma\notin\mathbb Q\)。因为若有理，则分母至多为固定数乘 \(L_N\)，而 \(\lambda-c=1.007>1\)，故两组解最终都精确满足 \(A=S\gamma\)。

## 行列式与面积

由素数定理，\(\log D_N=(17/24+o(1))N\)。其实贡献主项的是 \(p/N\) 在
\((0,1/4]\cup(1/4,1/3]\cup(3/8,1/2]\cup(3/4,1]\)
的素数，端点误差和更高次幂均为 \(o(N)\)。记 \(\kappa=17/24\)。
两组投影独立必有
\[
 \|z\|_1\|z'\|_1\ge e^{\lambda N}/(\gamma D_N)
\]
因为 \(SA'-S'A\) 是 \(2/D_N\) 的非零整数倍。若希望同一指数 \(c\) 容纳两组，至少要 \(2c\ge\lambda-\kappa\)。故可用的区间是
\[
 0.305833\ldots=(\lambda-\kappa)/2\le c<\lambda-1=0.32 .
\]
若把 \(\lambda\) 提到理论上限 \((3/2)\log(1+\sqrt2)\)，则 \(2(\lambda-1)-(\lambda-\kappa)\) 约为 0.03039。面积允许的余量并未保证两组独立解存在。

## 暂时去掉提升条件后的精确分界

取所有整数对 \(S,T\)，允许暂时没有原始系数向量 \(z\)。记
\[
 \Lambda_N=\{(S,A): S,T\in\mathbb Z,\ A=2SH_u+2T/D_N\},\quad
 F_N(S,A)=\max(|S|,e^{\lambda N}|S\gamma-A|).
\]
相继极小值记为 \(\mu_1(N),\mu_2(N)\)。有
\[
 \liminf_{N\to\infty}\frac{\log\mu_2(N)}N=
 \begin{cases}
 (\lambda-\kappa)/2&\gamma\notin\mathbb Q,\\
 \lambda-1&\gamma\in\mathbb Q.
 \end{cases}
\]
由 Minkowski 第二定理，\(\mu_1\mu_2\asymp e^{\lambda N}/D_N\)，因此下极限至少为 \((\lambda-\kappa)/2\)。
若下极限严格更大，则存在 \(\epsilon>0\)，使全部充分大 \(N\) 都满足
\(\mu_1(N)\le e^{((\lambda-\kappa)/2-\epsilon)N}\)。
把 \(\Lambda_N\) 的最短向量乘 \(u+1\) 后即在 \(\Lambda_{N+1}\) 中，因为最多丢掉分母 \(u+1\)，且 \(H_u\) 最多增加 \(1/(u+1)\)。新范数至多增加 \(e^\lambda(u+1)\) 倍，仍小于 \(\mu_2(N+1)\)。所以从某处起在 \((S,A)\) 坐标中最短方向固定。其斜率是有理数，并且随 \(N\) 逼近 \(\gamma\)，故 \(\gamma\) 必为有理数。

反之若 \(\gamma=a/b\)，则 \(S=2bL_N/D_N,\ A=S\gamma\) 在格内。其范数为 \(e^{(1-\kappa+o(1))N}\)，而任何不在此直线上的向量范数至少为 \(e^{(\lambda-1+o(1))N}\)，后者指数更大。对直线上的非零向量，所有 \(\delta N<p\le N\) 且不整除 \(D_N\) 的素数都必须整除 \(S\)，这是因为它们不超过 \(u\)，而 \(pH_u\) 模 \(p\) 非零。令 \(\delta\downarrow0\)，即得 \(\log\mu_1(N)/N\to1-\kappa\)。再次使用相继极小值乘积即证。

这个二维分界本身仍是等价转换。证明整数系数的存在还需要控制对数消去后的原像长度。



