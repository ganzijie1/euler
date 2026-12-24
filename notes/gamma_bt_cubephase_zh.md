# 平方与立方下标逼近的误差振荡

沿用[有理系数单极点](gamma_bt_cubepole_zh.md)的 \(A_N\)。令
\[
 r_N=\frac{\sqrt{\pi N}}2,\qquad
 L_N=\frac{4\pi\sqrt{N/(2\pi)}\,e^{-r_N}}{N\, N!\,(2\pi)^N},\qquad
 \theta_N=\frac{N\pi}2+\frac\pi4-r_N+\frac1{2\pi}+\frac\pi{16}.
\]
则
\[
 \gamma-A_N=3L_N(\cos\theta_N+o(1)).
\]
特别地相邻两项误差各自除以 \(3L_N,3L_{N+1}\) 后，平方和趋于 1。由此整函数 \(\sum_{N\ge1}(A_N-\gamma)z^N\) 的阶为 1，型为 \(1/(2\pi)\)，因为 \(\limsup(N!|A_N-\gamma|)^{1/N}=1/(2\pi)\)。沿无穷多个下标，误差乘最简分母的对数为 \((1+o(1))N^3\)。

## 推导

立方项由前篇估计为 \(o(L_N)\)。平方项令 \(x=\sqrt t\)，写
\[
 P_N(x)=\prod_{j=1}^N(1+ix/j^2)^{-1}.
\]
取 \(X\) 为形状 \(N\)、速率 \(2\pi\) 的 Gamma 变量。部分分式的两项互为共轭，给出
\[
 W_N(G(j^{-4}))=\frac{2\Gamma(N)}{(N!)^2(2\pi)^N}
 \Re\left(i^N\mathbb E\frac{P_N(X)}{1-e^{-2\pi X}}\right).
\]
省去分母带来的期望误差至多 \(\sum_{m\ge2}m^{-N}\)，因为 \(|P_N|\le1\)。置 \(m=N/(2\pi)\)，在 \(m/2\le x\le2m\) 上，由双曲正弦的无穷乘积与尾部对数展开，
\[
 P_N(x)=2\pi\sqrt{ix}\exp(-\pi\sqrt{ix}+ix/N)(1+O(N^{-1})).
\]
这里取实部为正的平方根，尾部对数的二次误差至多 \(O(x^2/N^3)\)。区间外的概率由 Gamma 母函数知为 \(O(e^{-cN})\)。

写 \(Z=(X-m)\sqrt N/m,\ C=(1+i)\sqrt\pi/2\)。将乘积除以
\(2\pi\sqrt{im}\exp(-C\sqrt N+i/(2\pi))\)，则在每个固定有界的 \(Z\) 区间上一致趋于 \(\exp(-CZ/2)\)。整个中间区域的模由 \(O(e^{|C||Z|})\) 控制，而 \(\mathbb E e^{uZ}=e^{-u\sqrt N}(1-u/\sqrt N)^{-N}\) 对任意固定实数 \(u\) 最终有界。因此可取正态极限并交换期望，得到因子
\[
 e^{C^2/8}=e^{i\pi/16}.
\]
代回即得。这个误差式允许个别下标的余弦接近零，不能据此断言每个下标的误差都有同阶下界。
