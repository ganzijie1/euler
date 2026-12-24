# 假设欧拉常数有理时的两种分母下界

取非零整数 \(b,k\) 和有理数 \(Y\)，设
\[
 |b(\gamma+k\log2)-Y|\le e^{-T},\qquad T\to\infty .
\]
记 \(D=\operatorname{den}Y\)，假设 \(\gamma=a/q\) 为固定有理数。

## 任意分母

由 [Marcovecchio 的论文第 1 页](https://www.impan.pl/shop/publication/transaction/download/product/82234#page=1)，可用 \(\mu=3.57455391\) 作为 \(\log2\) 的无理度上界。用分母 \(qD|bk|\) 逼近 \(\log2\)，误差不超过 \(e^{-T}/|bk|\)。分母必趋于无穷，否则会有有界分母逼近无理数。因此
\[
 \mu\log D+(\mu-1)\log|bk|\ge T-O(1)
\]
使用的是论文的严格上界。特别地，对[单次伸缩](gamma_inverse_dyadic_zh.md)的 \(L=2^k\ge d^\alpha\) 及 \(T=d\log(L/(C_0\log d))\)，有
\[
 \log(|b|D)\ge (0.27975-o(1))d\log L.
\]

## 分母中各素数幂有共同上限

记 \(L_N=\operatorname{lcm}(1,\ldots,N)\)。若 \(D\mid L_N\)，且 \(\log|bk|=o(N)\)，则
\[
 T\le(1+7.84/9.57+o(1))N .
\]
取[区间积分](gamma_bernoulli_window_zh.md)中的两个相邻阶数 \(m,m+1\)，其中 \(m=\lceil(1+\varepsilon)N/9.57\rceil\)，\(\varepsilon>0\) 充分小。令 \(c=L_N(Y-b\gamma)\)，因 \(q\mid L_N\)，\(c\) 是整数。且
\[
 |bkL_N\log2-c|\le L_N e^{-T}.
\]
两个整数 \(cA_i+bkL_N B_i\) 不能同时为零，理由是积分为正而常数项异号。对非零的一个有
\[
 1\le |bk|L_N(\log2)e^{-9.57i}+e^{7.84i}L_N e^{-T}.
\]
第一项趋于零，取对数并令 \(\varepsilon\) 趋于零可得结论。此处 \(B_i\) 指积分的有理部分。

因此，对上述伸缩且 \(\log|bk|=o(T)\)，约分后的 \(Y_L\) 的分母中至少有一个素数幂达到 \((0.54968-o(1))T\)。这里若分母的最大素数幂 \(N\) 沿子列为 \(o(T)\)，任意分母下界与 \(\log D\le\log L_N\) 已经矛盾，因此可用 \(\log|bk|=o(N)\)。

这些估计给出在有理假设下必须出现的分母，还需要独立的分母上界才能推出矛盾。

## 改善受限分母的常数

取整系数多项式
\[
 P(y)=y^{30}(1-6y+y^2)^6(1-5y+y^2)^3(1-9y+7y^2-y^3).
\]
它的次数为 51。[区间核验](check_gamma_log_polynomial.py)分别将下列两段区间放大到 \([0,0.171573]\)、\([0.171572,5.828428]\)，用有向舍入和递归二分验证
\[
 \max_{[0,3-2\sqrt2]}|P|<e^{-74.72},\qquad
 \max_{[3-2\sqrt2,3+2\sqrt2]}|P|<e^{59.61}.
\]
两次验证分别使用 188 和 875 个子区间。[数值搜索](search_gamma_log_polynomial.py)只用于挑选因子。

令 \(m\) 为不小于 \((1+\varepsilon)N/74.72\) 的最小偶数。对 \(P(y)^m\) 和 \((1-6y+y^2)P(y)^m\) 做同一个积分。次数至多 \(51m+2<N\)。前者和后者在积分实区间上均几乎处处为正，而在常数项积分圆上几乎处处分别为正和负。因此仍有两个整数不同时为零。固定二次因子至多带来常数倍损失，得
\[
 T\le(1+59.61/74.72+o(1))N,\qquad N\ge(0.55624-o(1))T.
\]
