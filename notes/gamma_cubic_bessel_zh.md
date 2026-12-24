# 三阶级数的指数误差和二进尺度

受[二阶 Brent–McMillan 计算](https://www-fourier.univ-grenoble-alpes.fr/~demailly/source_files/gamma_brent_mcmillan/gamma_gazmath_eng.pdf)启发，令
\[
 A(x)=\sum_{n\ge0}\frac{x^{3n}}{(n!)^3},\qquad
 B(x)=\sum_{n\ge0}\frac{x^{3n}H_n}{(n!)^3}.
\]
正整数 \(x\) 时把两者截到 \(n=4x\)，记截断后的比值为 \(R(x)\)，即以 \(B\) 的截断作分子。下面得到
\[
 R(x)-\gamma-\log x=
 \frac{4\pi}3 e^{-9x/2}
 \left(\sin\left(\frac{3\sqrt3}2x+\frac{\pi}3\right)+O(1/x)\right).
\]
此处没有认定该公式首次出现。

## 积分表示

对 \(\Re w>0\) 定义
\[
 K(w)=\int_{\mathbb R^2}\exp(-w(e^u+e^v+e^{-u-v}))\,du\,dv.
\]
对正实 \(w\)，代换 \(t=we^u,\ z=we^v\)，这是三个指数核在乘法群上的卷积在 \(w^3\) 处的值。故
\[
 K(w)=\frac1{2\pi i}\int_{c-i\infty}^{c+i\infty}\Gamma(s)^3w^{-3s}\,ds,\qquad c>0 .
\]
Stirling 估计将公式延拓到整个右半平面。取 \(w_\pm=x e^{\pm\pi i/3}\)，相减使被积函数出现 \(2i\sin\pi s\)。由 \(\Gamma(-n+z)=(-1)^n(1+(H_n-\gamma)z+O(z^2))/(n!z)\) 得
\[
 K(w_-)-K(w_+)=6\pi i\big[B(x)-(\gamma+\log x)A(x)\big].
\]
移线到 \(\Re s=-N-1/2\) 后，用 Gamma 递推移回 \(1/2\)，余项绝对值至多为常数乘 \(x^{3N+3/2}/\Gamma(N+3/2)^3\)，固定 \(x\) 时趋零。

## 主项和截断

相位 \(e^u+e^v+e^{-u-v}\) 在原点有唯一最小值三，Hessian 行列式为三。沿上述两射线，二维 Laplace 展开给出
\[
 K(w)=\frac{2\pi}{\sqrt3\,w} e^{-3w}(1+O(1/x)).
\]
同样，从常数项公式
\[
 A(x)=\frac1{(2\pi)^2}\int_{[-\pi,\pi]^2}
 \exp(x(e^{iu}+e^{iv}+e^{-i(u+v)}))\,du\,dv
 =\frac{e^{3x}}{2\pi\sqrt3\, x}(1+O(1/x)).
\]
两个展开均可在半径 \(x^{-2/5}\) 的盘内 Taylor 展开，三次项由奇性消失，四次项和三次项平方在高斯积分下相对量为 \(O(1/x)\)，盘外由实部损失控制。代回得正弦公式。截断尾从 \(4x\) 起的项比至多 \(1/64\)，由 Stirling 公式，除以 \(A(x)\) 后尾误差至多
\[
 O\left((1+\log x)e^{-(12\log4-9)x}\right),\qquad12\log4-9>9/2 .
\]

## 确定非零与分母问题

记 \(x=2^\ell\)，则
\[
 C(x)=(\ell+1)R(x)-\ell R(2x)
\]
是有理数且 \(|C(x)-\gamma|\ll(\ell+1)e^{-9x/2}\)。若相位为 \(\theta\)，下一个相位为 \(2\theta-\pi/3\)。两正弦没有公共零点，故其中一个绝对值有固定正下界。因而对每个充分大的 \(x\)，至少一个 \(y\in\{x,2x\}\) 满足
\[
 |C(y)-\gamma|\asymp (1+\log y)e^{-9y/2}.
\]
若能在这些尺度的无穷子列上证明 \(C(y)\) 的约分分母为 \(o(e^{9y/2}/\log y)\)，就能排除有理性。

另一个用法是保留 \(\log2\)。设 \(R(x)=a/b\) 既约。若 \(v\gamma\in\mathbb Z\)，则
\[
 \|vb\ell\log2\|\ll_v b e^{-9x/2}.
\]
由[OpenAI 曲线周期子空间定理的二进推论](gamma_sondow_twoblocks_zh.md)，对任意 \(\epsilon>0\)，左端至少为 \((vb\ell)^{-1-\epsilon}2^{v_2(vb\ell)}\) 对充分大参数成立。这里直接用二变量子空间定理，二进处用坐标形式。特别地大尺度上必须有 \(\log b\ge (9/4-o(1))x\)。这只是有理假设的必要条件。

[有限核对](verify_gamma_cubic_bessel.py)精确构造了 \(x=2,\ldots,2048\) 的 11 个二幂上的有理数，用实球检查归一化误差与正弦主项的距离小于 \(1/x\)。\(x=2048\) 时 \(R(x)\) 的约分分母有 280105 个二进制位。分母增长是目前的主要缺口。
