# 三阶逼近在所有整数尺度上的误差下界

沿用[三阶积分表示](gamma_cubic_bessel_zh.md)，记 \(E(x)=R(x)-\gamma-\log x\)。用 [OpenAI 曲线周期整数子空间定理](https://github.com/openai/math/blob/2c4c41bc28c6b9ea621a8ca587988cfff55c269c/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean#L172-L184) 的[二次单项式推论](gamma_ein_hp_difference_all_phase_zh.md)，对每个固定 \(\epsilon>0\) 以及所有充分大的正整数 \(x\) 有
\[
 x^{-1-\epsilon}e^{-9x/2}\ll_\epsilon |E(x)|\ll e^{-9x/2}.
\]
此前的[固定有限素数集结果](gamma_cubic_bessel_phase_zh.md)在相应子列上的多项式损失更小。

## 第一项修正

写 \(D=w\,d/dw\)。由 Mellin 积分的平移及 \(\Gamma(s+1)=s\Gamma(s)\)，有 \(D^3K=-27w^3K\)。而 \(D^3 A=27w^3 A\) 由级数直接得到。沿 \(\arg w=\pm\pi/3\) 时，鞍点展开给出
\[
 K(w)=\frac{2\pi e^{-3w}}{\sqrt3 w}\left(1-\frac1{9w}+O(|w|^{-2})\right).
\]
事实上闭子扇形内的 Laplace 展开逐阶可微，亦可用 Cauchy 公式对提出指数后的余项求导。作用于 \(w^s e^{-3w}\) 时 \(D^3+27w^3\) 产生的乘子为
\[
 27(s+1)w^2-(9s^2+9s+3)w+s^3.
\]
故首个待定系数满足 \(-3-27a=0\)。在正实轴对 \(A\) 同理得到修正 \(+1/(9x)\)。

利用 \(K(xe^{-i\pi/3})-K(xe^{i\pi/3})\) 的公式及截断估计，
\[
 E(x)=\frac{4\pi}3e^{-9x/2}
 \left[\left(1-\frac1{6x}\right)
 \sin\left(\frac{3\sqrt3}2x+\frac\pi3-\frac{\sqrt3}{18x}\right)+O(x^{-2})\right].
\]
角度除以 \(\pi\) 后，线性项系数 \(3\sqrt3/(2\pi)\) 超越，其余系数也在曲线周期域中。二次单项式推论说明与最近整数的距离对任意 \(0<\epsilon<1\) 最终大于 \(x^{-1-\epsilon}\)。这足以控制余项。

## 去掉对数

对任意整数 \(x\ge2\)，都有有理逼近
\[
 B(x)=2R(x)-R(x^2),\qquad B(x)-\gamma=2E(x)-E(x^2).
\]
故全部整数尺度上都有 \(\log|B(x)-\gamma|=-9x/2+O(\log x)\)。由[单尺度分母界](gamma_cubic_bessel_multigraded_zh.md)及有理数加法的分母整除性，
\[
 \log\operatorname{den} B(x)\ge
 \log\operatorname{den}R(x^2)-\log\operatorname{den}R(x)
 \ge (12-o(1))x^2\log x.
\]
这里 \(\log\operatorname{den}R(x)=O(x\log x)\) 由截断式直接清分母。因此这组逼近的直接清分母误差趋于无穷。
