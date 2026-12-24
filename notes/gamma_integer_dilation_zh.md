# 正整数取样与有限对数条件

对 \(r,n\ge1\)，记 \(c_i=(-1)^{i-1}\binom ri\)，定义
\[
 V_r(n)=\sum_{i=1}^r\frac{c_i}i\log(n(n+1)\cdots(n+i-1)).
\]
由[同时伸缩](gamma_common_dilation_zh.md)的积分表示作用于 \(\log\Gamma(n+u)-\log\Gamma(n)\)，
\[
 V_r(n)=H_{n-1}-\gamma+E_r(n),\quad
 E_r(n)=\sum_{k=n}^{\infty}\int_0^{1/k}\prod_{i=1}^r\frac{it}{1+it}\,dt .
\]
这里使用 Gamma 递推消去前 \(n-1\) 项。换元 \(z=1/t\) 给出
\[
 E_r(n)=\int_n^\infty \frac{\lfloor z\rfloor-n+1}{z^2}
 \frac{dz}{\binom{z+r}r}.
\]
因此 \(E_r(n)\) 严格递减，且
\(E_r(n)\le r!(n^{-r-1}+n^{-r}/r)/(r+1)\)。

对整数 \(w_n\) 记 \(W_n=\sum_{k\le n}w_k\)，要求 \(w\) 有限支撑、\(W_n\ge0\) 且不全为零。记 \(S=\sum w_n,\ A=\sum w_nH_{n-1}\)。若 \(A\) 为整数，且
\[
 \sum_n w_n V_r(n)=0,
\]
则
\[
 0<S\gamma-A=\sum_{n\ge1} W_n\int_0^{1/n}\prod_{i=1}^r\frac{it}{1+it}\,dt
 \le \frac{r!}{r+1}\sum_{n\ge1} W_n n^{-r-1}.
\]
若 \(W_n\le M\) 且首个非零位置为 \(N\)，另有上界 \(M E_r(N)\)。

记 \(P_r(X)=\sum_{j=1}^r(1-X)^{j-1}/j\)。对数条件等价于
\[
 \prod_{k\ge1} k^{[X^k]P_r(X)\sum_n w_n X^n}=1 .
\]
这是由于 \((1-X)P_r(X)=\sum_i c_i(1-X^i)/i\)，可对 \(X\) 微分并在 \(X=1\) 比较常数。清分母后可按素因子精确核验。

## 有理上下界与证书

令 \(K_r(t)=\prod_{i=1}^r it/(1+it)\)。在 \(0<t\le1/n\) 上，
\(rn/(n+r)\le tK'_r(t)/K_r(t)\le r\)。
从 \(t\) 积分到 \(1/n\)，再对 \(t\) 积分，得到
\[
 \frac{1}{(1+r)n\binom{n+r}r}
 \le\int_0^{1/n}K_r(t)\,dt\le
 \frac{1}{(1+rn/(n+r))n\binom{n+r}r}.
\]
截断尾部用
\(\sum_{n\ge N}1/(n\binom{n+r}r)=1/(r\binom{N-1+r}r)\)，即相邻倒二项式之差求和。

在 \(r=28,\ 40\le n\le160\) 上，[整数权重](gamma_integer_dilation_28.json)由[格搜索](check_gamma_integer_dilation.py)得到。[独立有理数核验](verify_gamma_integer_dilation.py)只使用标准库，将尾部从 500 开始估计，给出
\[
 7.07\cdot10^{-13}<366172690495750572868\,\gamma-
 211360613013287869235<8.55\cdot10^{-13}.
\]
这个样本没有给出任意大阶的统一构造。
