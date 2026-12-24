# 两个 K 值的线性形式

记 \(I=I_0(2),J=I_1(2),\kappa=K_0(2),\lambda=-K_1(2)\)。令
\[
 L(h)=a+bI+cJ+d\kappa+e\lambda,\qquad h=(a,b,c,d,e)\in\mathbb Z^5.
\]

## 若欧拉常数有理

由零点对数展开及其导数
\[
 (\kappa,\lambda)=(g(1),\theta g(1)-I/2)-\gamma (I,J).
\]
若 \(\gamma\in\mathbb Q\)，这是有理可逆换基。由[直接五数估计](gamma_bessel_pade5_zh.md)得每个非零 \(h\) 满足
\[
 |L(h)|\ge H^{-4-O(1/\log\log H)},\qquad H=\max |h_i|\to\infty.
\]
因而若找到一条精确非零系数关系，或对某个 \(\epsilon>0\) 找到任意大的 \(H\) 及 \(|L(h)|<H^{-4-\epsilon}\)，即可推出 \(\gamma\) 无理。

## 无条件的限制

标准 Wronskian 恒等式 \(J\kappa-I\lambda=1/2\) 给出
\[
 (d'I+e'J)L(h)-(dI+eJ)L(h')
 =(d'I+e'J)(a+bI+cJ)-(dI+eJ)(a'+b'I+c'J)+(de'-ed')/2 .
\]
若 \(h,h'\) 线性无关且至少一个尾对非零，右侧一定不为零。事实上由 \(I,J\) 的[代数独立性](gamma_bessel_algebraic_zh.md)，若为零，则常数项强迫两个尾对成比例，继而其余分量也成同一比例。两尾对同为零时由三数线性无关处理。因此五个数中至少四个在有理数上线性无关。若维数恰为四，则唯一关系解出 \(\kappa,\lambda\in\mathbb Q(I,J)\)，再由 \(I,J,g(1)\) 的代数独立性可知 \(\gamma\) 超越。

使用 Chudnovsky、Fischler 和 Rivoal 的[预印本定理 1](https://hexagonmath.org/pdf/2612.00136v1#page=3)，对两个高度至多 \(H\) 的独立整数行有
\[
 \max(|L(h)|,|L(h')|)\ge H^{-11-o(1)}.
\]
这是因为右端是 \(1,I,J,I^2,IJ,J^2\) 的高度 \(O(H^2)\) 的半整数线性形式，属于有理系数 E 函数值的六维情形。当两尾对成比例时可直接消去两个 K 值，使用[三数估计](gamma_bessel_pade3_zh.md)即得 \(H^{-5-o(1)}\)。

这些无条件限制均不能保证存在打破有理假设下界的线性形式。
