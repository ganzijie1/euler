# 小整数系数的 Cauchy 变换不能在固定区间指数衰减

设 \(c_1,\ldots,c_M\) 为不全零的整数，\(\log\max(1,\|c\|_\infty)=o(M)\)。写
\[
 F_M(z)=\sum_{j=1}^M\frac{c_j}{z-(j/M)^2}.
\]
对任意固定非退化闭区间 \(I\subset(-\infty,0)\)，有
\[
 \log\int_I |F_M(x)|\,dx=o(M).
\]

## 从区间到矩

上界由紧集上 \(|F_M|+|F'_M|\le e^{o(M)}\) 得出，这里紧集避开 \([0,1]\)。若下界不成立，沿子列积分至多 \(e^{-\delta M}\)，\(\delta>0\)。由导数界，在 \(I\) 的中间一半有一致上界 \(e^{-\delta M/3}\)。否则一个点的绝对值超过该界，导数控制给出长度至少 \(e^{-\delta M/3-o(M)}\) 的区间保持一半幅度。

在以上小区间为直径的上半圆盘应用两常数定理，得到一个固定内圆盘上的指数小界。再沿 \(\mathbb C\setminus[0,1]\) 中有限条相交圆盘链用三圆定理，覆盖 \(|z|=2\)。故某个固定 \(\delta'>0\) 满足 \(\max_{|z|=2}|F_M(z)|\le e^{-\delta'M}\)。

对 \(r\ge1\) 取整值偶多项式
\[
 P_r(y)=\binom{y+r}{2r}+\binom{y+r-1}{2r},\qquad P_0=1 .
\]
它的次数为 \(2r\)。\(P_r(M\sqrt z)\) 是多项式，在 \(|z|=2\) 上绝对值至多 \(2(3M)^{2r}/(2r)!\) 对 \(1\le r\le M\) 成立。于是可固定小的 \(\epsilon>0\)，使 \(0\le r\le\epsilon M\) 时
\[
 \left|\sum_j c_jP_r(j)\right|
 =\left|\frac1{2\pi i}\oint_{|z|=2}F_M(z)P_r(M\sqrt z)\,dz\right|<1.
\]
左端为整数绝对值，故这些和全部为零。由次数三角性，得到 \(\sum c_j j^{2r}=0\) 对同样的 \(r\) 成立。

## 单位圆上的矛盾

令 \(J=\max\{j:c_j\ne0\}\)，取整系数多项式
\[
 P(z)=z^J\sum_{j=1}^J c_j(z^j+z^{-j}).
\]
常数项为非零整数，系数绝对值和为 \(e^{o(M)}\)。在单位圆上 \(e^{-iJ\theta}P(e^{i\theta})\) 的 Taylor 系数由前述偶矩控制，故对某一固定小弧 \(|\theta|\le\epsilon/(4e)\) 有 \(|P(e^{i\theta})|\le e^{-cM}\)，其中 \(c>0\)。确实对 \(\cos(j\theta)\) 用阶数 \(2\lfloor\epsilon M\rfloor+1\) 的 Taylor 公式，余项至多为 \((M|\theta|)^{2\lfloor\epsilon M\rfloor+2}/(2\lfloor\epsilon M\rfloor+2)!\)。圆周其余部分取 \(e^{o(M)}\) 的上界。于是 \(\log|P|\) 的圆周平均值严格为负，与 Jensen 公式给出的下界 \(\log|P(0)|\ge0\) 矛盾。

## 在连续尺度上的应用

取 \(M\sim\eta d\log d,\ \eta>0\)，\(w_j=j^{2d}c_j\)，假设 \(\log\max(1,\|c\|_\infty)=o(M)\) 且头 \(d\) 个偶倒数矩消失。置
\[
 K(t)=\sum_j w_j\frac{t^2}{j^2+t^2},\qquad
 \|K\|_*=\int_0^\infty |K(t)|\frac{2\,dt}{t(e^{2\pi t}-1)} .
\]
由多项式除法和矩消去，
\[
 K(t)=(-1)^dt^{2d+2}\sum_j \frac{c_j}{j^2+t^2}.
\]
在 \(\alpha M<t<2\alpha M\) 用上面的结论于 \(z=-(t/M)^2\)，得
\[
 \log\|K\|_*\ge 2d\log M-4\pi\alpha M-o_\alpha(M).
\]
令 \(\alpha\downarrow0\)。另一方面直接用 \(|K|\le\sum|w_j|\min(t^2,1)\) 即得
\[
 \log\|K\|_*=2d\log M+o(M).
\]
因此[逐块舍入](gamma_quantum_bessel_dense_round_zh.md)所构造的序列若核保持同号，则 \(|b\gamma-a|=\|K\|_*\) 必然很大。要得到趋零的非零线性形式，必须控制正负部分的抵消或改变系数条件。
