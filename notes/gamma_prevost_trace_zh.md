# 分支按同余类求和得到的实测度

对 \(k\in\mathbb Z\)，设
\[
 a_0=\gamma,\qquad
 a_k=-\int_0^\infty \frac{u e^{-u}}{u^2+4\pi^2 k^2}\,du\quad(k\ne0).
\]
这是[分支导数](gamma_prevost_branches_zh.md)中对 \(1/(\log x+2\pi i k)\) 取实部积分，零分支额外加 \(1/(1-x)\) 去掉极点。该列绝对可和，定义在 \(\widehat{\mathbb Z}\) 上的实测度。对 \(d\ge1,\ j\bmod d\)，记圆柱集上的质量
\(I_{d,j}=\sum_{k\equiv j\bmod d}a_k\)，令 \(\xi=\exp(2\pi i j/d)\)。则
\[
 I_{d,0}=H_{d-1}+\frac1{2d}-\log d,\qquad
 I_{d,j}=\frac1{2d}+\log|1-\xi|+\sum_{h=1}^{d-1}\frac{\Re(\xi^h)}h\quad(j\ne0).
\]
在 \(d=1\) 得总质量 \(1/2\)。原点单点质量为 \(\gamma\)。

## 推导

用双曲余切的部分分式，在 \(0<x<1\) 上被积函数为
\[
 \frac{\mathbf1_{j=0}}{1-x}+\frac1{2d}
 -\frac1d\Re\frac1{1-\xi x^{1/d}}.
\]
由非零下标各项同号且积分绝对可和，可以逐项积分。令 \(x=t^d\)，非零剩余类用几何级数或多项式除法积分。零剩余类在端点 \(t=b<1\) 截断，去除常数项后原函数取值为
\(-\log(1-b^d)+\log(1-b)+\sum_{h=1}^{d-1}b^h/h\)，故得公式。

写 \(I_{d,j}=R_{d,j}+L_{d,j}\)，以 \(L\) 记对数项。对每个正整数 \(m\)，两部分分别有
\[
 \sum_{l=0}^{m-1}I_{md,j+ld}=I_{d,j}.
\]
对 \(L\) 用 \(\prod_{\eta^m=\xi}(1-\eta)=1-\xi\)，当 \(\xi=1\) 时去掉根 1 后乘积为 \(m\)。对 \(R\) 用差。尽管和为有限实测度，\(L_{d,0}=-\log d\) 与 \(R_{d,0}\sim\log d\) 分别发散，两者均不能单独给出有限总变差的实测度。

## Fourier 系数

对 \(0<h<d\)，单位根正交性给出
\[
 \sum_{j\bmod d}e^{-2\pi i jh/d} I_{d,j}
 =\frac12\int_0^1\frac{2-x^{h/d}-x^{1-h/d}}{1-x}\,dx.
\]
在频率零时为 \(1/2\)。故原点质量也可由右边在 \(h/d\in[0,1]\) 上的连续平均得到。有限层公式只涉及分圆数域和代数数的对数，测度的原点取值需要经过无限层。

