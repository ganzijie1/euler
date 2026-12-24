# 伸缩公式的正密度与有理数检验

沿用[正整数取样](gamma_integer_dilation_zh.md)中的 \(S,A,V_r,P_r\)，只要求 \(A\) 为整数且 \(\sum w_n V_r(n)=0\)。写
\[
 W(x)=\sum_n w_n x^{n-1},\qquad
 L_r(x)=\frac{\int_x^1(1-v)^r\,dv/v}{(1-x)(-\log x)}.
\]
则
\[
 S\gamma-A=\int_0^1 W(x)L_r(x)\,dx .
\]
事实上 \(\int_0^1x^{z-1}(1-x)^r dx=1/(z\binom{z+r}r)\)。再除以 \(z\) 等于把被积函数中的 \((1-x)^r\) 换为 \(\int_x^1(1-v)^r\,dv/v\)。在 \(z\ge n\) 上积分后对 \(n\) 的尾部求和得到公式，非负积分可交换顺序。

由单调性或积分直接比较，
\[
 \frac{(1-x)^{r-1}}{r+1}\le L_r(x)\le(1-x)^{r-1}.
\]
下界来自相对于均匀分布，递减权 \(1/v\) 使递减函数 \((1-v)^r\) 的加权均值增大。故若 \(W\ge0\) 且非零，单个 Beta 积分就给出双边有理估计。

更一般地，令 \(W=x^{N-1}Z\)，记 \(X\) 服从 \(\mathrm{Beta}(N,r)\) 分布。写
\[
 h_r(x)=L_r(x)/(1-x)^{r-1},\quad
 \mu=\mathbb E Z(X),\quad \sigma^2=\mathbb E Z(X)^2-\mu^2 .
\]
若 \(N>2\)，则
\[
 \left|\frac{(r+1)(S\gamma-A)}{\mathrm B(N,r)}-\mu\right|
 \le \sqrt{\mu^2+\sigma^2}
 \sqrt{\frac{r(r+1)}{(N-1)(N-2)}} .
\]
因为 \(1\le (r+1)h_r(x)\le1/x\)，右侧由 Cauchy 不等式得到。可通过减去常数后估计方差来改善这一判据。
## 更强的均值检验

写 \(F_r(x)=(r+1)h_r(x)\)。令 \(a=1-x\)，则
\[
 F_r(x)=(r+1)
 \frac{\int_0^1 t^r/(1-at)\,dt}{\int_0^1 1/(1-at)\,dt}.
\]
两个积分对 \(a\) 的对数导数是 \(t/(1-at)\) 的加权平均，都在 \([0,1/x]\) 内，故
\(|F'_r(x)|\le F_r(x)/x\le1/x^2\)。因而
\(|F_r(x)-F_r(y)|\le |1/x-1/y|\)。取独立同分布的两个样本，可得
\[
 \operatorname{Var}(F_r(X))\le\operatorname{Var}(1/X)
 =\frac{r(N+r-1)}{(N-1)^2(N-2)}=:v .
\]
当 \(\mu\ge0\) 时，利用协方差和 \(1\le F_r(X)\le1/X\)，得到
\[
 \mu-\sigma\sqrt v\ \le\
 \frac{(r+1)(S\gamma-A)}{\mathrm B(N,r)}
 \ \le\ \frac{N+r-1}{N-1}\mu+\sigma\sqrt v .
\]
这里 \(\mu,\sigma^2,v\) 均为有理数。特别是当 \(r\asymp N\) 时，只要求均值比标准差的比例超过一个 \(O(N^{-1/2})\) 的阈值。验证非零性时可将 \(w\) 整体取负。

