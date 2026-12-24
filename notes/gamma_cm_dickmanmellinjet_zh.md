# 共同的有限处系数与实积分的对数权重

对在正实轴无极点的有理函数 \(R(t)=\sum_{j\ge-h}r_j t^j\)，在 0 附近考虑
\[
 J_p(u)=\sum_{j\ge-h}r_j(1+u)_j,\qquad
 J_\infty(u)=\frac{1}{\Gamma(1+u)}\int_0^\infty t^u e^{-t}R(t)\,dt.
\]
其中 \((1+u)_{-k}=1/\prod_{i=0}^{k-1}(u-i)\)。实端先取收敛域再亚纯延拓。有限处只需逐个 Laurent 系数求和，固定次数 a 的系数在 j 为正时赋值至少 \(v_p(j!)-a\lfloor\log_p j\rfloor\)，所以在好素数处收敛。

若从常数项到 L 次项，各项都在所有充分大素数处取相同有理值，则 \(J_\infty\) 的相应系数也等于这些有理数。极部总是 \(\rho/u\)，其中 \(\rho=\operatorname{res}_0 e^{-t}R(t)\,dt\)。

## 逐阶下降

负幂部分由 Gamma 递推在所有地方给出同一有理函数，故只考虑 R 在 0 正则的情形。常数项的断言由[共同阶乘和](gamma_cm_dickmanadelic_zh.md)给出，并得到 \(R=P'-P\)，其中 P 在非负实轴无极点。

设 \(T=(P-P(0))/t\)。在每个地方 v，都有
\[
 J_v(u;R)=-P(0)-uJ_v(u;T).
\]
有限处用 \(j(1+u)_{j-1}-(1+u)_j=-u(1+u)_{j-1}\)，实端用分部积分。于是对 L 归纳即可。每次下降还把每个非零有限极点的阶数降低一。若 R 在非零有限点的最高极点阶数为 h，且从常数到 \(h-1\) 次系数均取共同有理值，那么这类极点不可能存在。

## 两个实端常数不能同时消失

设 \(J_v=\rho/u+c+du+\cdots\)，其中 c 和 d 在所有充分大素数处取共同有理值，且 \(\rho\ne0\)。实端的两个有限部为
\[
 \begin{aligned}
 I_0&=\operatorname{FP}\int_0^\infty e^{-t}R(t)\,dt=c-\rho\gamma,\\
 I_1&=\operatorname{FP}\int_0^\infty e^{-t}R(t)\log t\,dt
 =d-\gamma c+\rho(\gamma^2/2+\pi^2/12).
 \end{aligned}
\]
这是将 \(J_\infty\) 乘 \(\Gamma(1+u)\) 后取常数和一次项。有限部与展开系数的一致性可在原点逐个减去 Laurent 主部后积分验证。于是
\[
 I_0^2-2\rho I_1=c^2-2\rho d-\rho^2\pi^2/6.
\]
由 \(\pi\) 超越，右侧超越。特别若 \(I_0=0\)，则 \(I_1\) 必为超越数。这种消元法不能单独排除 \(I_0=0\)。
