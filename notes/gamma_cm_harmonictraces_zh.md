# 调和数的阶乘级数与单位根

固定正整数 m，令 \(0\le r<m\)，取 \(H_0=0\) 及通常的调和数。定义
\[
 C_r=\sum_{n\equiv r\bmod m}\frac1{n!},\qquad
 A_r=\sum_{n\equiv r\bmod m}\frac{H_n}{n!},\qquad
 T_r=A_r-\gamma C_r .
\]
求和从非负整数开始。下文用 [Chudnovsky、Fischler、Rivoal 定理 1](https://hexagonmath.org/pdf/2612.00136v1#page=3) 和[共同分母的抽屉论证](gamma_cm_projectmeasure_zh.md)。

## 若欧拉常数有理

对向量 \((C,T)\) 的任意 h 个不同坐标组成的向量 y，以及任意 \(\epsilon>0\)，存在依赖于 m、选择及 \(\epsilon\) 的正数 c，使
\[
 \max_j |y_j-a_j/B|\ge c B^{-1-1/h-\epsilon}
 \quad(B\in\mathbb Z_{>0},\ a\in\mathbb Z^h).
\]
去掉 \(\epsilon\) 后的幂次由 Dirichlet 同时逼近达到无穷多次。

事实上，令 \(\operatorname{Ein}(z)=\sum_{k\ge1}(-1)^{k-1}z^k/(k\,k!)\)。
对 \(\sum H_n z^n/n!\) 求导后减去原函数得 \((e^z-1)/z\)，故该级数等于 \(e^z\operatorname{Ein}(z)\)。单位根筛给出
\[
 (C_r,A_r)=\frac1m\sum_{\zeta^m=1}\zeta^{-r}e^\zeta(1,\operatorname{Ein}(\zeta)).
\]
在指数和 Ein 的自变量中同时乘 z，便得到在 1 取这些值的 E 函数，筛选后的 Taylor 系数有理。由 [Ein 取值的独立性](gamma_ein_value_orbit_zh.md)，任一代数系数线性关系中，各 \(\operatorname{Ein}(\zeta)\) 的系数必须为零。由傅里叶矩阵可逆，所有 A 的系数为零。再由 Lindemann–Weierstrass 及相同的可逆性，所有 C 和常数的系数也为零。若 \(\gamma\) 有理，从 A 换到 T 是可逆有理变换，故可应用引文。

## 去掉有理假设后

令
\[
 V_r=\sum_{\substack{n\ge1\\n\equiv r\bmod m}}
 \frac{(-1)^{n-1}}{n\,n!}-\gamma\,\mathbf1_{r=0}.
\]
有循环卷积 \(T=C*V\)。当 \(m\ge2\) 时，全部 C 和 \(V_1,\ldots,V_{m-1}\) 的任意 h 个坐标无条件满足上界所述的逼近限制，证明同上。对 V 的全部 m 项，有理假设下的指数是 \(1+1/m\)，无条件可从后 m−1 项得到 \(1+1/(m-1)\)。卷积的逆矩阵含指数值，不能直接保留整数分母。

当 m 为偶数时，令 \(u=\sum T_r,\ v=\sum(-1)^r T_r\)。由于
\[
 u-e^2v=e(\operatorname{Ein}(1)-\operatorname{Ein}(-1)),
\]
右侧与 \(1,e^2\) 在有理数域上线性无关。用定理 1 得
\[
 \max(|u-a/B|,|v-b/B|)\gg_\epsilon B^{-3-\epsilon}.
\]
若 \(\gamma\) 有理，直接对 u 和 v 使用同时逼近界可把 3 换成 \(3/2\)。这里 v 使用实值的 \(\operatorname{Ein}(-1)-\gamma\)，没有引入负实轴上复对数的虚部。

以上只给出了反证所需的精度。尚无无穷多组超出有理假设下限制的逼近。
