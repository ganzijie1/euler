# 欧拉常数的一列严格正矩

令 \(P_j\) 为[对照测度的正交多项式](gamma_bt_cubepositive_zh.md)，置 \(Q_j(t)=(-1)^j P_{2j}(2\sqrt t)\)。因为 \(Q_j(-1)=(2j+1)^2\)，有
\[
 e_j=\frac1{2j+1}\int_0^\infty\frac{Q_j(t)w(t)}{1+t}\,dt
 =(2j+1)\gamma-b_j,\qquad w(t)=\frac1{e^{2\pi\sqrt t}-1},
\]
\[
 b_j=\frac{2j+1}2+\frac1{2j+1}\int_0^\infty
 \frac{Q_j(-1)-Q_j(t)}{1+t}\,w(t)\,dt\in\mathbb Q .
\]
有理性来自 \(w\) 的各阶伯努利矩。这里 \(Q_j\) 本身可变号，但对每个非零实多项式 \(A(u)=\sum a_j u^j\) 在 \([0,1]\) 非负的情形，均有
\[
 0<\gamma(A(1)+2A'(1))-\sum a_j b_j\le(\gamma-1/2)\max_{[0,1]} A .
\]

## 正测度

设 \(\lambda\) 是实轴上密度为 \(e^{-2|s|}\) 的概率测度，\(\sigma\) 是密度为 \(1/(\pi^2+s^2)\) 的概率测度。令 \(\eta=\lambda+\lambda*\sigma\)。其 Fourier 变换为
\[
 \widehat\eta(x)=\frac{1+e^{-\pi|x|}}{1+x^2/4}.
\]
令 \(x=2\sqrt t\)，则 \(w(t)=(1+e^{-\pi x})v(t)\)。由前篇的生成函数积分及 Fubini 定理，
\[
 e_j=\frac1{16}\int_{\mathbb R}
 \tanh^{2j}(s/2)\operatorname{sech}^2(s/2)\,d\eta(s).
\]
这给出了 \([0,1]\) 上支撑为全区间的正测度 \(\nu\)，使 \(e_j=\int u^j d\nu(u)\)，总质量为 \(\gamma-1/2\)。其中 \(\nu\) 是带权测度在 \(s\mapsto\tanh^2(s/2)\) 下的像。于是
\[
 e_j-2e_{j+1}+e_{j+2}=-b_j+2b_{j+1}-b_{j+2}>0 .
\]
乘以 \((1-u)^2\) 后全部矩有理。任意具有同一有理矩列的有限正测度在 \([0,1)\) 上被唯一确定，由多项式稠密性即得。原测度在 1 处没有原子。

## 精确递推

记 \(\mu_j=\int Q_j(t)w(t)\,dt\)。通过生成函数作偶部提取，得到
\[
 16\sum_{j\ge0}\mu_j z^{2j}
 =1-\frac1{z^2}+\frac1{(1-z^2)\operatorname{arctanh}^2z}.
\]
事实上在 \(x=2\sqrt t\) 变量下，偶延拓的测度为 \(|x|/(4(e^{\pi |x|}-1))\,dx\)。其指数矩母函数为 \((\csc^2 y-y^{-2})/4\)，由几何展开及余割平方部分分式即得，代入 \(y=2i\operatorname{arctanh}z\) 并除以 \(1-z^2\)。

由正交多项式生成函数求导得 \(2xP_l=(l+1)(P_{l+1}+P_{l-1})\)。令 \(c_j=(2j+1)b_j\)，则
\[
 (2j+2)c_{j+1}
 =\left(4j+2+\frac{16}{2j+1}\right)c_j-2jc_{j-1}+\frac{16\mu_j}{2j+1},
\quad c_0=\tfrac12 .
\]
取 \(j=0\) 时省去前一项。该式由对 \(tQ_j\) 的三项展开积分得到，\((2j+1)^2\) 满足相应的齐次式。特别地 \(b_1=31/18\)。
