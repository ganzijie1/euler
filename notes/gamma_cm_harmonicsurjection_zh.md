# 不要求小范数时，各个归一化值能取哪些有理数

令 \(\mathcal Q=[X,2X]\cap\mathbb P\)。记
\[
 A_q(t)=\sum_{a=1}^{q-1}(qt+a)^{-1},\qquad
 e_q=\min_{0\le t<q}v_q(A_q(t))-1.
\]
对固定 C，假设 \(Y_q\) 是绝对值不超过 \(X^C\) 的有理数，分母中每个最高素数幂至多 \(X^C\)。对充分大的 X，存在质量一、对数和零、无常数项的整系数多项式 P，使
\[
 Z_q(P)=Y_q\quad(q\in\mathcal Q)
\]
的充要条件为 \(v_q(Y_q)\ge e_q\) 对所有 q 都成立。P 可取次数 \(X^{O_C(1)}\)，且 \(\log(1+\|P\|)=O_C(X^2)\)。

## 局部指数

由[低阶同余](gamma_cm_harmoniccriterion_zh.md)，每个 \(A_q(t)\) 被 \(q^2\) 整除。由于 \(A_q(0)=H_{q-1}\ne0\)，用其分母整除 \(\operatorname{lcm}(1,\ldots,q-1)\) 得
\[
 1\le e_q\le (1+o(1))q/\log q.
\]
记 \(u=e_q+1\)。模 \(q^{u+1}\) 将 \(A_q(t)\) 按 qt 展开，得到次数至多 u 的多项式。因 \(u<q-2\)，在 \(0,\ldots,q-1\) 上全部被 \(q^u\) 整除就保证了各系数都被 \(q^u\) 整除，使用模 q 可逆的 Vandermonde 矩阵即可。除以 \(q^u\) 后得到非零的模 q 多项式，次数小于 \(q-2\)。

因此 \(L_q(x^j)=\sum_{t<j}A_q(t)\) 除以 \(q^u\) 后模 q 是 j 的非常数多项式，在 0 取零，次数至多 \(u+1\)，由差分求和得到。于是
\[
 q^{-e_q}Z_q(x^j)\equiv -q^{-u}L_q(x^j)\pmod q .
\]
这既给必要性，也说明存在 \(1\le j<q\) 使
\[
 V_q=(1-F_q)(x^j-x^q),\qquad v_q(Z_q(V_q))=e_q.
\]
该列质量与对数和均为零。

## 充分性

从 P=x 出发，令 \(t_0=\lceil10X\rceil\)，按[共同值构造](gamma_cm_harmonicexactcommon_zh.md)定义 \(f_q(t_0)\)。用 \(V_q\) 的整数倍逐行匹配 \(Y_q\) 到这一精度，同时令系数在其余各 r 处模 \(r^{f_r(t_0)}\) 为零。由必要性和中国剩余定理，各系数的对数高度为 \(O(X^2)\)。

再按原来的分层办法从这个 \(t_0\) 升至 \(X^7\) 精度。此处只需范数至多 \(\exp(O(X^2))\)，因此所有系数的原有上界 \(\exp(8X^2)\) 已够用，不需要第一层有很大的差分阶数。至此实数误差至多 \(\exp(O_C(X^2))\)，因为对质量与对数和均为零的改变量，伸缩组合的绝对值由其范数的常数倍控制。

最后调用[实数右逆](gamma_cm_harmonicrealstep_zh.md)的证明。该处未取整的线性算子范数至多 \(e^{(3+o(1))X}\)，针对当前误差得到的范数仍至多 \(\exp(O_C(X^2))\)。未归一化列的系数取整带来的误差独立于输入大小，故仍保留 q 进条件并达到 \(e^{-X^5}\) 的实数精度。接着[精确还原](gamma_cm_harmonicexactlift_zh.md)完成。

## 对共同值的含义

令 \(M=\prod_{q\in\mathcal Q}q^{e_q}\)。共同值必须属于分子被 M 整除的有理数，满足上述分母条件的此类值全部能实现。特别是
\[
 (1+o(1))X\le\log M\le (3/2+o(1))X^2/\log X .
\]
对任意固定 \(\lambda>0\)，在 \((2X,X^4]\) 中选不同素数的乘积 D，使 \(Me^{\lambda X}\le D\le X^4Me^{\lambda X}\)。令 a 为 \(\gamma D/M\) 的最近整数。取 \(Y_q=Ma/D\)，得到
\[
 |Y_q-\gamma|\le e^{-\lambda X},\quad
 \log\operatorname{den}(Y_q)\le\log M+\lambda X+O(\log X).
\]
这个构造本身无法推翻有理性假设。将 \(\gamma\) 换成任何固定非零有理数，仍有同样的结论。
