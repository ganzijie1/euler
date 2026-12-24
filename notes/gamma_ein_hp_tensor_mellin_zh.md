# 高阶同余的生成函数与实数端

取[高阶同余公式](gamma_ein_hp_tensor_high_zh.md)中的函数
\[
 F(x)=\sum_{j\ge0}\frac{x^j}{(j!)^3},\quad
 B(x)=\sum_{j\ge0}\frac{H_jx^j}{(j!)^3},\quad M(x)=B(x)/F(x).
\]
令 \(x=r^3\)，当 \(r\to+\infty\) 时
\[
 M(r^3)=\log r+\gamma+
 \frac{4\pi}3 e^{-9r/2}
 \left(\sin(3\sqrt3 r/2+\pi/3)+o(1)\right).
\]

## Mellin 反演

在 \(c>0\) 的竖线上取
\[
 G(y)=\frac1{2\pi i}\int_{c-i\infty}^{c+i\infty}\Gamma(s)^3 y^{-s}\,ds,
 \qquad |\arg y|<3\pi/2.
\]
正实轴上作两次 Mellin 卷积再缩放，得到
\[
 G(w^3)=\int_{\mathbb R^2}\exp[-w(e^u+e^v+e^{-u-v})]\,du\,dv
\]
并由解析延拓推广至 \(\Re w>0\)。因此
\[
 \frac{G(xe^{-i\pi})-G(xe^{i\pi})}{2\pi i}
 =3B(x)-(3\gamma+\log x)F(x).
\]
事实上积分核多出 \(\sin(\pi s)/\pi\)，在 \(s=-j\) 的留数恰为 \(x^j(3H_j-3\gamma-\log x)/(j!)^3\)。左移至 \(\Re s=-k-1/2\)，递推至 \(1/2+i t\) 后分母积的模至少为 \(\Gamma(k+3/2)/\Gamma(1/2)\)，剩余积分由 Stirling 指数衰减控制，故余项趋零。

积分相位在原点有唯一最小值 3，Hessian 行列式为 3。沿 \(\arg w=\pm\pi/3\) 有
\(G(w^3)\sim 2\pi e^{-3w}/(\sqrt3 w)\)，由原点附近作实尺度 \(|w|^{-1/2}\) 缩放及复高斯积分得到。外部的绝对值用 \(\Re w=|w|/2\) 控制。另一方面
\[
 F(r^3)=\int_{[-\pi,\pi]^2}
 e^{r(e^{iu}+e^{iv}+e^{-i(u+v)})}\frac{du\,dv}{(2\pi)^2}
 \sim\frac{e^{3r}}{2\pi\sqrt3 r}.
\]
此处实部仅在原点取最大值，二阶项同前取负。代回即得公式。

## 从生成函数到有限次数的独立性

若正整数 \(K_i\) 的正立方根 \(k_i\) 在 \(\mathbb Q\) 上线性无关，则 \(M(K_i x)\) 在 \(\mathbb C(x)\) 上代数独立。例子包括 \(1,2,4\) 这组参数。

设有非零多项式关系，清分母后把各变量换成 \(Z_i+L+\gamma+\log k_i\)，再取 \(x=r^3,\ L=\log r\)。所得关于 \(Z\) 的多项式至少有一个非零系数，每个非零系数的主项为 \(c r^h(\log r)^l\)，\(c\ne0\)。取权重 \(\sum_i k_i\nu_i\) 最小的单项式 \(Z^\nu\)，它唯一。代入
\(Z_i=M(K_i r^3)-\log r-\gamma-\log k_i\)。
可沿无穷序列使所有正弦的绝对值同时大于 \(1/2\)，由同时逼近将各相位的线性部分同时送到接近 \(2\pi\mathbb Z\) 即可。于是该项按指数速度压倒其余项，矛盾。

现在固定次数 \(D\)，取所有 \(|\nu|\le D\) 的单项式。存在 \(L=L(D,K)\)，使对所有充分大的素数 \(p\)，矩阵
\[
 \left(\prod_i (p I_{pN}(K_i))^{\nu_i}\right)_{0\le N\le4L,\ |\nu|\le D}
\]
在 \(\mathbb Q_p\) 上满列秩。因为生成函数单项式 \(\prod_i(-9M(-K_i x))^{\nu_i}\) 线性无关，取前 \(L+1\) 个 Taylor 系数即可得到满秩有理矩阵。对原矩阵每列分别施行 \(\Delta^{4m}|_0/(p^m(4m)!)\)，\(0\le m\le L\)。由[各层最高次项的乘法公式](gamma_ein_hp_tensor_high_zh.md)，模 \(p\) 后正是该系数矩阵。选一个非零有理子式，除去有限素数即得。

## 与极限关系的区别

对 \(K_i=1,2,4\)，上述满秩仍成立，然而 \(I_n(1)-2I_n(2)+I_n(4)\to0\)。所以有限次数的满秩结论不能直接传递给实数极限。在生成函数端，尺度变化 \(r\mapsto e^s r\) 确实给全部 \(M(K_i r^3)\) 同时增加 \(s+o(1)\)。提取常数项时需减去 \(\log r\)，这个减项也增加 \(s\)。要证明 \(\gamma\) 无理，仍需得到能改变常数项且保持原关系的作用。
