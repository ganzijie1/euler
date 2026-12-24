# 最少尺度消去圆周率幂后的带符号误差

沿用[移动尺度](gamma_cotangent_moving_zh.md)的记号。令 \(J=\lfloor N/2\rfloor\)，用 \(J+1\) 个不同正整数 \(m_i\)，选权重满足
\[
 \sum w_i=1,\qquad \sum w_i S(N,m_i)=0.
\]
则带符号误差 \(\sum w_i T(N,m_i)-\gamma\) 在 \(m_i=1,\ldots,J+1\) 时最小。此最小值为
\[
 \frac12\log J+\log\frac{2\pi}{\sqrt3}-\frac32\gamma+o(1).
\]
所以即使考虑全部项的相消，偏差仍趋向正无穷。

## 正积分表示

令 \(x_i=m_i^2\)，\(s=J-1/2\)，
\[
 F(z)=\sum_i\frac{x_i^z}{\prod_{l\ne i}(x_i-x_l)} .
\]
不同幂的消项条件和 Vandermonde 插值说明，归一化权重恰为 \(F(s)\) 各项除以 \(F(s)\)。对 \(J-1<z<J\)，
\[
 F(z)=\frac{\sin(\pi(J-z))}{\pi}\int_0^\infty
 \frac{t^z\,dt}{\prod_i(t+x_i)}.
\]
可将 \(t^J/\prod(t+x_i)\) 作部分分式展开，再积分 \(t^{z-J}/(t+x_i)\)。故 \(F(s)>0\)，而
\[
 \sum_i w_i\log m_i=\frac{F'(s)}{2F(s)}=\tfrac12\mathbb E\log t
\]
对应密度正比于 \(t^s/\prod(t+x_i)\)。增大任意一个 \(x_i\) 后，新旧密度比为正常数乘 \((t+x_i)/(t+x_i')\)，关于 \(t\) 递增。故期望递增，得出最小节点的选择。

## 连续整数节点

取 \(m_i=i,\ i=1,\ldots,J+1\)，记 \(V=\sum i^2\sim J^3/3\)。代入 \(y=V/t\) 后，密度正比于
\[
 y^{-1/2}\prod_i(1+y i^2/V)^{-1}.
\]
因 \(\max i^2/V\to0\)，乘积趋于 \(e^{-y}\)。乘积上界 \(1/(1+y)\) 对 \(y^{-1/2}(1+|\log y|)\) 可积，所以
\(\mathbb E\log t=\log V-\psi(1/2)+o(1)=\log V+\gamma+2\log2+o(1)\)。
代入 \(\sum w_iT(N,m_i)=-H_N+\log(2\pi)+\tfrac12\mathbb E\log t\) 并用 \(N\sim2J\) 得到结论。
