# 伸缩后的阶数集中在平方根尺度

沿用[伸缩概率公式](gamma_tree_dilation_zh.md)，固定整数 \(d\ge2\)，令 \(M\) 为随机阶数，其分布由 \(T_d W_k=\sum_m\Pr(M=m)W_m\) 定义。有
\[
 \frac{M-\sqrt d\,k}{\sqrt k}
 \ \Longrightarrow\ \mathcal N\left(0,\frac{d-\sqrt d}{3}\right).
\]
元系数的严格正性和总和已用[有理计算](verify_gamma_tree_dilation.py)核对 96 行。

## 由差分转到独立变量

置 \(h=\lfloor(m-1)/d\rfloor,\ s=k-h-1\)。由有限差分的积分表达式，
\[
 \Pr(M=m)=\frac md\,\mathbb E\left[\frac1X\Pr(B=s\mid X)\right],
 \quad X=h+1+\sum_{j=1}^s U_j ,
\]
其中 \(U_j\) 是独立 \([0,1]\) 均匀变量，给定 \(X\) 后 \(B\) 是独立 Bernoulli 变量之和，成功率 \(l/(dX)\)，\(1\le l<m,\ d\nmid l\)。

取 \(a=1/\sqrt d,\ L=(1+a)/2,\ m=\sqrt d\,k+y\sqrt k+O(1)\)，\(y\) 有界。令 \(x_0=\mathbb E X,\ \mu(x)=\mathbb E[B\mid X=x]\)。用一阶、二阶自然数求和公式得到
\[
 x_0=Lk+O(\sqrt k),\quad
 \frac{\mu(x_0)-s}{\sqrt k}=\frac aL y+O(k^{-1/2}),\quad
 \mu'(x_0)=-\frac{1-a}{L}+O(k^{-1/2}).
\]
事实上 \(\mu(x)=(d-1)m^2/(2d^2x)+O(m/x)\)，代入 \(x_0=(k+h+1)/2\) 即可。

给定 \(X=x_0+v\sqrt k\) 且 \(v\) 有界，条件方差除以 \(k\) 趋于
\[
 V_0=(1-a)\left(1-\frac{2a}{3L}\right)>0.
\]
条件局部中心极限定理给出
\[
 \sqrt k\Pr(B=s\mid X)\to
 (2\pi V_0)^{-1/2}\exp\left(-\frac{(ay/L-(1-a)v/L)^2}{2V_0}\right).
\]
这一估计可直接用 Fourier 反演得到。中心化后在频率 \(t/\sqrt k\) 处展开对数，余项为 \(O(|t|^3/\sqrt k)\) 对固定 \(t\) 成立。因成功率在固定紧子区间 \([c,1-c]\) 内的项有 \(\gg k\) 个，对 \(|t|\le\pi\sqrt k\) 特征函数模至多 \(e^{-c't^2}\)。后一估计对全部可能的 \(X\) 一致，故条件概率乘 \(\sqrt k\) 一致有界。

由通常的中心极限定理，\(v=(X-x_0)/\sqrt k\) 的分布趋于方差 \((1-a)/12\) 的中心正态。将前式平均并乘上 \(m/(dX)\to a/L\)，所得方差参数为
\[
 (L/a)^2\left(V_0+\frac{(1-a)^3}{12L^2}\right)=\frac{d-\sqrt d}3.
\]
由此得到概率质量乘 \(\sqrt k\) 在有界 \(y\) 上一致趋于相应正态密度。黎曼求和后由极限密度积分为 1 得到分布收敛。
