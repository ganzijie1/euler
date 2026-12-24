# 各个 Laguerre 根上需要的对数精度

考虑[有理逼近条件](gamma_laguerre_jensen_height_zh.md)中与 \(T\) 对易的情形。因谱简单且 \(T\) 有理，这些有理矩阵正好是 \(Q=q(T)\)，\(q\in\mathbb Q[t]\) 次数小于 \(n\)。这也可用 \(e_0,Te_0,\ldots,T^{n-1}e_0\) 是有理基来证明。

令 \(x_i\) 为 \(L_n\) 的根，\(y_i=\sqrt{x_i/n}\)，定义
\[
 G(y)=\int_0^2\log\frac{x+y}{|x-y|}\,\frac{\sqrt{4-x^2}}{\pi}\,dx .
\]
则 \(0\preceq Q-\log T\preceq e^{o(n)}D\) 等价于一致满足
\[
 0\le q(x_i)-\log x_i\le \exp(-2nG(y_i)+o(n)).
\]
在 \(T\) 的特征基中，若误差对角元为 \(d_i\ge0\)，则
\[
 \max_i d_i(D^{-1})_{ii}\le
 \|D^{-1/2}\operatorname{diag}(d_i)D^{-1/2}\|
 \le n\max_i d_i(D^{-1})_{ii}
\]
由秩一项的单调性及迹立得。用[行列式估计中的二次型比较](gamma_laguerre_jensen_zh.md)，可将逆矩阵换为 \(C^{-1}\)，损失多项式因子。由 Cauchy 行列式的余子式公式
\[
 (C^{-1})_{ii}=\frac{2\sqrt{x_i}}{\pi}\prod_{j\ne i}
 \left(\frac{y_i+y_j}{y_i-y_j}\right)^2.
\]
间距下界使截去距离 \(\delta\) 内的对数项后，每行平均误差一致为 \(O(\delta\log(2/\delta))\)。在远离对角的区域用连续截断和弱收敛，即得所需的一致估计。

特别地，\(-\log\lambda_{\min}(D)/n\to 2\max G=3.30748\ldots\)，因为逆矩阵范数在最大对角元及其 \(n\) 倍之间。对 \(0<y<2\)，对数势求导取主值，用 \(u=\sqrt{4-x^2}\) 换元得
\[
 G'(y)=\frac4\pi\bigl(b\operatorname{arctanh}b-1\bigr),
 \qquad b=\sqrt{1-y^2/4}.
\]
故最严格的精度出现在 \(b\operatorname{arctanh}b=1\)，即 \(y=1.10487\ldots\) 附近。
