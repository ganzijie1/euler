# 同时逼近时所需的有理函数次数

沿用[直接构造](gamma_direct_control_zh.md)，设 \(\lambda\ne0,\ U\ge2\)，且 \(e^{-T}<|\lambda|/2\)。在所有满足该文三个条件的有理函数中，最小次数（取约分后分子分母次数的最大值）满足
\[
 n_{\min}\asymp_\lambda d+U+\frac{T}{\log(2+T/U)}.
\]
常数与 \(S,L\) 无关。这里不限制系数高度。

## 下界

函数非常数，故 \(n\ge d+1\)。把区间线性映到 \([-1,1]\)，以 \(x\) 表示新变量。对任意复数 \(z\)，
\[
 \left|\int_{-1}^1 x\log|x-z|\,dx\right|\le 4.
\]
当 \(|z|\le2\)，正部由 \(\log3\) 控制，负部积分至多 \(\int_{-1}^1-\log|t|\,dt=2\)。当 \(|z|>2\)，减去常数 \(\log|z|\) 即可。按根分解并积分得
\[
 |\lambda|(U-1)/3\le 8n+e^{-T}.
\]
所以 \(U=O_\lambda(n)\)。

必要时取倒数使 \(\lambda>0\)。在区间内取 \(2n+2\) 个等距点，步长 \(h=(U-1)/(2n+1)\)，写 \(r=e^{\lambda h}\)。把分子分母在这些点的值写成 \(P(j),Q(j)\)，并归一化为 \(\max_{0\le j\le n}|Q(j)|=1\)。由 Newton 前向差分公式，\(|Q(j)|\le 3^{2n+1}\) 对所有点成立。由 \(U=O_\lambda(n)\) 得
\[
 |P(j)-e^\lambda r^j Q(j)|\le e^{-T+O_\lambda(n)}.
\]
令 \(E\) 为前移，\(\Delta=E-1\)。取 \(n+1\) 阶差分消去 \(P\)，可知多项式 \(W=(rE-1)^{n+1}Q\) 在前 \(n+1\) 点的绝对值至多 \(e^{-T+O_\lambda(n)}\)。在次数至多 \(n\) 的空间中
\[
 Q=(r-1)^{-n-1}\sum_{k=0}^n(-1)^k\binom{n+k}k
 \left(\frac r{r-1}\right)^k\Delta^k W .
\]
Newton 展开同样控制 \(W\) 在 \(0,\ldots,2n\) 上的值。因 \(r/(r-1)=O_\lambda(1+n/U)\)，代回归一化条件得到
\(T\le O_\lambda(n\log(2+n/U))\)。分 \(n\ge T\) 和 \(n<T\) 两种情况即可。

## 上界

在直接构造中把 Taylor 截断阶数改为
\(k=\lceil C_\lambda(U+T/\log(2+T/U))\rceil\)，舍入分母可任意增大。令 \(x=T/U\)。当 \(x\) 足够大时，\(\log(x/\log(2+x))\ge\frac12\log(2+x)\)。因此取足够大的 \(C_\lambda\) 即有
\(k\log(2k/(e|\lambda|U))\ge 4(T+(1+|\lambda|)U)\)，有界的 \(x\) 同样成立。其余步骤不改变次数的数量级。

在两尺度构造中取 \(U\asymp C^{1/3}\)，\(T\asymp m\log m,\ d=4m\)，最小次数为 \(\Theta_\lambda(C^{1/3})\)。原有理因子允许的总次数上界 \((1+C)\sum|b_x|\) 更大。该比较只涉及实区间上一致逼近，离散素数取样不能直接使用该下界。

