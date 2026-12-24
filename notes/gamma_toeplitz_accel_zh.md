# 固定分圆方向上的有理外推

取 \(n\ge1,\ Q=3^{2n+1},\ q_j=Q9^j,\ x_j=q_j^{-2}\) 对 \(0\le j\le n\)。记 \(R=81\)，
\[
 c_j=\prod_{i\ne j}\frac{x_i}{x_i-x_j},\quad
 D=\prod_{i=1}^n(R^i-1),\qquad
 B_n=\sum_{j=0}^n D c_j\beta_{q_j}.
\]
则 \(D c_j\) 为整数，\(3\nmid D\)，且
\[
 0<D\gamma-B_n=\exp(-4n^2\log3+O(n\log n)).
\]
此外 \(D\) 是这组系数 \(c_j\) 的最小公分母，因为 \(c_0=(-1)^n/D\)。整性由
\[
 D c_j=(-1)^{n-j}R^{j(j+1)/2}{n\brack j}_R
\]
得到，右边用 Gaussian 二项式。

## 正误差公式

由 \(\cosh\) 的标准无穷乘积作对数求导，
\[
 \frac{2q}{t}\tanh(t/(2q))
 =\sum_{h\ge0}\frac{8}{d_h^2}\frac1{1+t^2/(d_h^2 q^2)},
 \qquad d_h=(2h+1)\pi .
\]
权重和为 1。对 \(u>0\)，在零点的 Lagrange 插值给出
\[
 \sum_j c_j\frac{u x_j}{1+u x_j}
 =\prod_{j=0}^n\frac{u x_j}{1+u x_j}.
\]
代入[阈值公式](gamma_toeplitz_zh.md)得到
\[
 D\gamma-B_n=D\int_0^\infty\sum_{h\ge0}
 \frac8{d_h^2}\prod_{j=0}^n\frac{t^2x_j}{d_h^2+t^2x_j}\frac{dt}{e^t-1}.
\]
去掉分母中的 \(t^2x_j\) 给出不超过 \(D\prod x_j\) 乘以 \((2n+2)!\zeta(2n+3)\) 的上界。保留 \(h=0,\ 1\le t\le2\) 给出 \(D\prod x_j\exp(-O(n))\) 的下界。由 \(D\prod x_j=Q^{-2(n+1)}\prod_{i=1}^n(1-R^{-i})\) 得到所述估计。

## 固定权重

取 \(v\in\widehat{\mathbb Z}^\times\) 使三进分量为 2，其他分量为 1。由[半区间权重](gamma_toeplitz_weight_zh.md)，若 \(q\equiv3\bmod4\) 是 3 的幂，则
\[
 W_q(v)=4q\sum_{a=1}^{(q-1)/2}\big(4a/q-1/2-\lfloor4a/q\rfloor\big)=-2.
\]
因此 \(e^{B_n}\) 的投影权重在 \(v,-v\) 的差为 \(-4D\)，在三进处为单位。若 \(\gamma=a/b\)，则 \(e^{bB_n-aD}\) 从下逼近 1，权重差为 \(-4bD\)，三进赋值与 \(n\) 无关。此处关于投影权重的计算在形式单项式上成立，要将它用作尊重实际代数关系的作用，仍采用[定理 9.2 的假设](gamma_toeplitz_weight_zh.md)。
