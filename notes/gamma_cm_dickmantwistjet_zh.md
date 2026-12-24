# 有理参数的 Gamma 值分次能否传给导数

记 \(\mathcal P\) 为周期数的分式域。采用 [Litsey 论文定理 1.1 转述的 Gamma 单项式次数定理](https://hexagonmath.org/pdf/2612.01831v1#page=2)。按该定理，\(\prod\Gamma(x_i)^{n_i}\) 对 \(\mathcal P\) 的次数是 \(\sum n_i x_i\) 的最简分母，其中 \(x_i>0\) 为有理数，\(n_i\) 为整数。

## 从有理点到函数恒等式

固定正整数 N。每个分母整除 N 的正有理参数 Gamma 值都在
\(\mathcal P(\Gamma(1/N))\) 内，因为除以相同总权重的 \(\Gamma(1/N)\) 幂后权重为零。此域的自同构可取
\(\Gamma(1/N)\mapsto e^{2\pi i/N}\Gamma(1/N)\)，因为 N 次幂在基域里，最小多项式次数为 N。各层相容，给出统一的
\[
 \sigma\Gamma(x)=e^{2\pi i x}\Gamma(x),\qquad \sigma|_{\mathcal P}=1
\]
其中最后一项表示恒等映射。

取由 \(\Gamma(a+bt)\) 生成的亚纯函数域，\(a>0,\ a,b\in\mathbb Q\)，并加入 t 和所有在有理点正则时取值落在 \(\mathcal P\) 的基函数，限于 0 附近的芽。这里要求每个基函数在充分接近 0 的有理点有上述性质。变换
\[
 S\Gamma(a+bt)=e^{2\pi i(a+bt)}\Gamma(a+bt)
\]
并固定基函数，能保持一切函数恒等式。因为在足够小的正有理点应用 \(\sigma\)，再用解析唯一性即可。用逆变换同理，所以它是函数域自同构。对生成元在 0 正则、分母在 0 不为零的表达式，如果所用基函数在 0 也正则且值在 \(\mathcal P\) 内，取 0 值与变换相容。

## 一阶关系

设 \(R(t)=1/\Gamma(1+t)\)。对任意有理数 c，
\[
 (R-1-ct)'(0)=\gamma-c,\qquad
 S(R-1-ct)'(0)=\gamma-c-2\pi i
\]
其中第二式表示变换后再求导。故若能在这个线性族内证明 S 保持至少二阶的消失，就会得到无理性。恒等式的证明没有传递消失阶，因为在有理点非零的函数值经自同构后的大小不受控制。
## 保留递推和反射的对照

存在实轴上严格正、1 周期的实解析 H，满足
\[
 H(t)H(-t)=1,\quad H(0)=1,\quad H'(0)=-\gamma,
 \quad H(x)\in\overline{\mathbb Q}\quad(x\in\mathbb Q).
\]
将所有不同于 1 的 \(\cos(2\pi x),\ x\in\mathbb Q\) 枚举为 \(v_n\)。从常数 \(\gamma/(4\pi)\) 开始，逐次加
\(c_n(X-1)\prod_{i<n}(X-v_i)\)，使在 \(v_n\) 的数值成为有理数，且新增项在 \(|X|\le n+1\) 上的上确界小于 \(2^{-n-4}\)。因可选择任意近的有理目标，这一步总是可行。极限 S 是整函数，在 \([-1,1]\) 上绝对值小于 \(1/2\)，在 1 处取初始常数。令
\[
 H(t)=\frac{1-\sin(2\pi t)S(\cos(2\pi t))}
 {1+\sin(2\pi t)S(\cos(2\pi t))}.
\]
直接验证所有条件。

于是 \(\widetilde R=H R\) 的有理参数值具有相同分次，保留递推 \((1+t)\widetilde R(t+1)=\widetilde R(t)\) 及反射乘积 \(\widetilde R(t)\widetilde R(-t)=R(t)R(-t)\)。但 \(\widetilde R'(0)=0\)，而变换后导数为 \(-2\pi i\)。在 0 外的有理点，\((\widetilde R(t)-1)/t\) 的变换值趋于 \(-2\pi i\)，在 0 处先取可去奇点的值再作数域变换则得到 0。分次、递推、反射和实解析性合在一起仍不够。此例未要求 Gamma 的乘法公式或实对数凸性。
