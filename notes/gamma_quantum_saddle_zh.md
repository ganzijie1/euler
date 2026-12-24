# 去伸缩系数的振荡主项

用[两层组合](gamma_quantum_noscale_zh.md)的记号，固定奇素数 p。置
\[
 r=(n/p)^{1/p},\quad \alpha=\pi/p,\quad c=2(1-\cos\alpha),\quad
 \phi=2r\sin\alpha-2n\alpha-\alpha/2 .
\]
则
\[
 A(n)-\gamma=-\frac{2\pi}{p-1}e^{-cr}(\sin\phi+O_p(r^{-1/2})),
 \qquad
 B(n)-\gamma=\frac{2\pi}{(p-1)^2}e^{-cr}(\sin\phi+O_p(r^{-1/2})).
\]
特别地实数误差上界比任意负幂更小。主项可能接近零，这个展开本身不给出逐点下界。

## 系数积分

写 \(I(x)=I_0(2x), S(x)=\sum_{k\ge1}H_k x^{2k}/k!^2\)。在 \(x^2=z\) 下，
\(Q(n)/n!^2=[z^n]I(x)I(x^p)\)。将
\[
 E(z)=(S(x)-\gamma I(x))I(x^p)-I(x)(S(x^p)-\gamma I(x^p))/p
\]
的同次系数除以这个系数再乘 \(p/(p-1)\)，即为 \(A(n)-\gamma\)。

沿 \(z=r^2 e^{i\theta}\) 作 Cauchy 积分，把 \([-\pi,\pi]\) 分成 p 个以 \(2j\alpha\) 为中心、半宽 \(\alpha\) 的区间，\(|j|\le(p-1)/2\)。记
\[
 \delta=\theta-2j\alpha,\quad x=r e^{ij\alpha+i\delta/2},
 \qquad y=r^p e^{ip\delta/2}.
\]
因 I 和 S 均为偶函数，\(x^p\) 可换为 y。由 [Bessel 函数的零点展开](https://dlmf.nist.gov/10.31)，
\[
 E(z)=\frac{ij\pi}{p} I(x)I(y)
 +K_0(2x)I(y)-I(x)K_0(2y)/p.
\]
其中对数差来自主支 \(\log x-(\log y)/p\)。

## 各区间的贡献

记 \(R=r^p\)。使用[大变量展开](https://dlmf.nist.gov/10.40)，在闭右半平面有
\(|K_0(2w)|\ll |w|^{-1/2}e^{-2\Re w}\) 对大参数成立，另由积分表示 \(|I(w)|\le e^{2\Re w}\)。因此去掉 Cauchy 积分共同因子 \(r^{-2n}/(2\pi)\) 后，两个含 K 的项总计 \(O(e^{2R}+e^{2r})\)，比第一对侧峰指数小。

记 \(z_j=e^{ij\alpha}\)。同样去掉公共因子，区间 j 对 \(I(x)I(y)\) 的贡献是
\[
 \frac{e^{2R+2rz_j-2inj\alpha}}{4\pi\sqrt{rR}}
 e^{-ij\alpha/2}\frac{2\sqrt\pi}{p\sqrt R}
 (1+O_p(r^{-1/2})).
\]
为核实，把 \(\delta\) 限在固定小邻域外时，\(2\Re y\le(2-c_p)R\) 使贡献指数小。邻域内两个 I 的渐近主项均为 \(e^{2w}/\sqrt{4\pi w}\)，相对误差 \(O_p(1/r)\)。代入 \(v=p\sqrt R\,\delta/2\)，有
\[
 2y-in\delta=2R-v^2+O_p(|v|^3/\sqrt R),\quad
 2x=2rz_j+O_p(r|v|/\sqrt R).
\]
积分误差为 \(O_p((1+r)/\sqrt R)\)，可用
\(|e^u-1|\le |u|\max(1,e^{\Re u})\) 及高斯上界
\(e^{-\kappa v^2+O_p(r|v|/\sqrt R)}\) 逐项积分。因 \(p\ge3\)，这给出所需误差。

分母由 \(j=0\) 决定，分子该项乘数为零，余下以 \(j=\pm1\) 为主。合并共轭项即得第一个展开。将 n 换成 pn 后 r 乘以 \(p^{1/p}>1\)，故第二个展开随之成立。
