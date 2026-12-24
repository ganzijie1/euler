# 临界修正系数的下一项

沿用[临界系数](gamma_cm_critical_zh.md)记号，令
\[
 a=\log4,\quad c_\alpha=\int_1^{1+\alpha}s^2\,ds,\quad
 \Phi(v)=-\frac1a\sum_{k\in\mathbb Z,\ k\ne0}
 \Gamma(-2\pi ik/a)e^{2\pi ikv}.
\]
则
\[
 \frac{C_\alpha H_n}{n}
 =\ell+\log_4(n c_\alpha)+\frac12+\frac{\gamma}{\log4}
   +\Phi(\log_4(n c_\alpha))+o(1).
\]
在二次幂上相位只随 \(\ell\) 的奇偶交替。

## 乘积替换

记 \(X=\sum_j x_j^{-1}=nc_\alpha+O(1)\)。在 \(u\) 的正紧区间上，
\[
 L(Pq)=\ell+\sum_{r\ge0}(1-e^{-X4^{-r}})+O(1/n).
\]
确实，\(r=0,1\) 处对应的乘积至多为 \(e^{-X/4}\)。对于 \(z=4^{-r},\ r\ge2\)，由 \(1\le x_j^{-1}\le4\) 和对数展开，
\(0\le e^{-Xz}-P(z)\le Cnz^2 e^{-Xz}\)。又 \(|q(z)-q(0)|\ll z\)，\(1-q(0)\) 指数小。误差由 \(\sum_{r\ge2}(z+nz^2)e^{-Xz}=O(1/n)\) 控制，可在 \(Xz=1\) 处拆分为几何尾与指数尾。

## 指数和

设 \(Y\) 服从均值为 1 的指数分布。上述指数和为
\[
 \mathbb E\max(0,1+\lfloor\log_4(X/Y)\rfloor).
\]
去掉截断的误差至多 \(\sum_{j\ge1}e^{-4^j X}\)。用 \(\mathbb E\log Y=-\gamma\)，及 \(1/2-\{t\}\) 的 Fourier 级数，取期望后即得到 \( \log_4 X+1/2+\gamma/a+\Phi(\log_4 X)\)。严格地可先取 Fejér 平均再用有界收敛，取期望后的级数由 Gamma 函数在虚轴上的指数衰减绝对收敛。

## 鞍点的精度

在鞍点的固定正紧邻域内，未归一化密度相对于 \(dy,\ y=t/n\) 是 \(e^{-nJ(y)}\) 乘以上下有正的常数界的函数，其中 \(J\) 是[误差指数](gamma_cm_pair_den_zh.md)中的目标函数。这来自光滑 Riemann 和的有界余项。由于 \(J''(y_\alpha)>0\)，归一化后的 \(\mathbb E|y-y_\alpha|=O(n^{-1/2})\)，直接用局部二次上下界积分即可。因而分母中的 \(nS\) 相对于基础积分为 \(C_\alpha+O(n^{-1/2})\)，误差乘 \(\log n\) 仍趋零。代入即证。

这一推导中 \(\gamma\) 来自指数分布的对数矩。若假定 \(\gamma\) 有理，上式左侧涉及分母增长很快的有理比值和 \(C_\alpha\)，并没有推出周期函数的取值为代数数。

