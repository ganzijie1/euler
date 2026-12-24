# 无限尺度的偏差与奇数 Dirichlet 级数

取[连续尺度权重](gamma_cotangent_saddle_zh.md)，固定 \(J\ge1\)，令 \(L\to\infty\)。记 \(S_{J,L}=\sum_{i=1}^L w_i\log i\)，
\(Z(s)=\sum_{n\ {\rm odd}\ge1}n^{-s}\)。则
\[
 S_{J,L}\searrow S_{J,\infty}=H_{2J+1}-\gamma-\log\pi+
 \frac{Z'(2J+2)}{Z(2J+2)} .
\]
由此
\[
 H_{2J+1}-S_{J,\infty}=\gamma+\log\pi+
 \frac{\log3}{3^{2J+2}}+O(5^{-2J}).
\]

## 计算

令 \(t=x^2\)，则 \(S_{J,L}\) 是在正半轴上按
\(x^{2J}\prod_{i=1}^L(1+x^2/i^2)^{-1}dx\)
归一化后的 \(\log x\) 期望。每增加一个因子，按密度比单调性，期望严格减小。取 \(L=J+1\) 的密度为可积控制，使用
\[
 \prod_{i\ge1}(1+x^2/i^2)=\sinh(\pi x)/(\pi x).
\]
于是期望等于
\[
 \left.\frac{d}{ds}\log\!\left(2\Gamma(s)\pi^{-s} Z(s)\right)\right|_{s=2J+2},
\]
来自 \(1/\sinh(\pi x)=2\sum_{m\ge0}e^{-(2m+1)\pi x}\)。由奇数求和首项给出误差。

联合[中心系数](gamma_cotangent_coefflimit_zh.md)，令 \(B_J=b_J/4-H_{2J}-1/(4J+2)\)。则
\[
 \tfrac12\left(B_J+H_{2J+1}-S_{J,\infty}\right)
 =\gamma+O(e^{-c\sqrt J}).
\]
两侧的 \(\log\pi\) 消掉，但仍有 \(\pi^2\) 多项式和正整数对数。
