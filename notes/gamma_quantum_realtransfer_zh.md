# 同一有理矩阵的实端增长与局部群作用

取整数 \(d\ge2\)，令 \(I(z)=\sum z^n/(n!)^2,\ S(z)=\sum H_n z^n/(n!)^2\)，并记 \(D=z\,d/dz\)。使用去掉对数的矩阵
\[
 A(z)=\begin{pmatrix}
 I-2DS&-DI\\
 2S&I
 \end{pmatrix},\quad
 C_d(a)=\begin{pmatrix}1&0\\(1-1/d)a&1/d\end{pmatrix},\qquad
 M_a(z)=A(z)C_d(a)A(z^d)^{-1}.
\]
由 \(D(2S/I)=1-I^{-2}\) 得 \(\det A=1\)。对有理 a，这些是有理系数整函数。

## 实端的唯一增长降阶

定义
\[
 F_a(z)=(M_a)_{21}
 =2S(z)I(z^d)-(2/d)I(z)S(z^d)+(1-1/d)a I(z)I(z^d).
\]
在正实轴上用 \(K(z)=2K_0(2\sqrt z)\)，则
\(2S(z)=K(z)+(\log z+2\gamma)I(z)\)，故
\[
 F_a(z)=K(z)I(z^d)-I(z)K(z^d)/d
 +(1-1/d)(a+2\gamma)I(z)I(z^d).
\]
由贝塞尔正轴渐近 \(I(z)\sim e^{2\sqrt z}/(2\sqrt\pi\,z^{1/4})\)，\(K(z)\sim\sqrt\pi z^{-1/4} e^{-2\sqrt z}\)，得到
\[
 \lim_{z\to+\infty}
 \frac{\log|F_a(z)|-2z^{d/2}}{2\sqrt z}
 =\begin{cases}-1&a=-2\gamma,\\+1&a\ne-2\gamma.\end{cases}
\]
这两个渐近也可用 I 的余弦积分和 K 的双曲余弦积分，在零点对相位取二次项得到。

## 同一个 d 对全部大素数

保持 d 固定。对每个 \(p\ge5\)，作 \(z=\rho x,\ \rho^{(p-1)/2}=p\)。记 \(\mathcal K\) 为临界圆盘过收敛分式域。因 \(d>1\)，\(A(z^d)\) 的全部项属于 \(\mathcal K\)。

在[联合解域](gamma_quantum_pv_zh.md)的证明中，\(T=\log x-g(\rho x)\) 在 \(\mathcal K(I,DI)\) 上超越。同一证明适用于 \(g(\rho x)\) 本身，因为 D 导数在此域中，且级数系数无界，不能属于此域。故 \(I,DI,S\) 在 \(\mathcal K\) 上代数独立。由 \(D(2S/I)=1-I^{-2}\) 可恢复剩余条目。由此 \(M_a\) 的四个矩阵元在 \(\mathcal K\) 上的全部多项式关系由 \(\det M_a=1/d\) 生成。确实，左右乘可逆常数域或基域矩阵可逆地给出对应的坐标变换，而行列式方程在一个条目非零的开集上允许用其余三个条目解出该项。

更具体地，固定 \(I,DI\)，对 \(2S/I\) 施加任意常数平移 t。这是微分域自同构，因 \(D(2S/I)\) 被固定。它把 A 的第一列加上 t 倍第二列，因而
\[
 M_a\longmapsto M_{a+t/(1-1/d)} .
\]
所以局部群作用在全部斜率上传递。这里的 \(z^d\) 没有乘 \(p^{-2}\)，故与[标准 Frobenius 的斜率偏差](gamma_quantum_cone_zh.md)属于两种不同的比较。

## 仍缺的输入

实数处的增长降阶唯一指定了斜率。无理性等价于具有此降阶的斜率不在 \(\mathbb Q\)。上述局部作用改变这个常数，同时保持过收敛分式域上的全部微分代数关系。它在局部函数域上定义，尚无法对实数处的增长率施加同一作用。
