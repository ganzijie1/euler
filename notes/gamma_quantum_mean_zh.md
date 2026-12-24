# 先取几何平均再作贝塞尔比较

对 \(p\ge5,\ h=(p-1)/2\)，令
\[
 \mathcal U=z\left(\prod_{a=1}^h\frac{U_a(z)}z\right)^{1/h},\qquad
 G_c=Z(c\mathcal U)/c.
\]
取常数项为 1 的根。实数处由[端点公式](gamma_quantum_threshold_zh.md)及[乘法公式](gamma_quantum_allp_zh.md)可知
\[
 \mathcal U(p^{-2}-)=p^{1/h},\qquad
 c_\infty=p^{-1/h}e^{-2\gamma}.
\]
这个正实缩放使 \(G_c\) 沿正轴恰在该端点发散。因为 \(\mathcal U\) 严格递增且 Z 的正轴发散点为 \(e^{-2\gamma}\)，这也唯一确定它。

在有限处，任意 \(c\in\mathbb C_p^\times\) 都满足
\[
 R_p(G_c)=\min\{p^{-1/h},\ p^{v_p(c)-\lambda}\},
 \qquad \lambda=(3+1/(p-1))/p .
\]
因此逐个参数先做过收敛比较再平均其对数，与先对坐标取几何平均再做一次比较，得到的局部收敛性质不同。

## 证明

取 \(\rho^h=p,\ b=1/h\)。由[等权乘积](gamma_quantum_productradius_zh.md)，
\(A(x)=\mathcal U(\rho x)/\rho\) 系数整，因为 \(1/h\in\mathbb Z_p\)。它的一次系数为 1，形式逆也整。由[贝塞尔逆函数的半径](gamma_quantum_mirror_zh.md)，\(Z(c\rho x)/(c\rho)\) 的半径为 \(p^{b+v_p(c)-\lambda}\)。若这个半径小于 1，与 A 复合保持该半径。

其余情形下 \(v_p(c)\ge\lambda-b>0\)。此时贝塞尔逆函数的带权系数界保证 \(B(x)=G_c(\rho x)/\rho\) 系数整。若 B 在闭单位圆盘收敛，因 \(v_p(c\rho)>b\)，\(I(c\rho B)\) 也在该闭圆盘收敛。于是
\[
 D\log A=\frac{D\log B}{I(c\rho B)^2}
\]
在该闭圆盘亚纯。但 \(D\log A-1\) 为[对数导数障碍](gamma_quantum_digitbarrier_zh.md)中的等权和除以 h，这给出矛盾。故 B 的半径恰为一。

在本问题里，若直接选 p 进单位作缩放，所得半径只有 \(p^{-\lambda}\)。即使允许任意分歧扩域内的缩放也至多提升到 \(p^{-1/h}<1\)。
