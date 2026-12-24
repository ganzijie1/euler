# 两个平方根分支的联合消失阶

采用[归一化圆周模型](gamma_ein_joint_jet_zh.md)，设
\[
 z=w^2,\quad U(w)=A(z)+wB(z),\qquad
 Q(X,z)=P(X,e^{-z},e^{\mathrm i z}).
\]
此时 \(A(0)=-1,\ B(0)=2/r\ne0\)。令
\[
 D=(X-A(z))^2-z B(z)^2,\qquad
 Q=\sum_{\ell\ge0}D^\ell (a_\ell(z)+(X-A(z))b_\ell(z)).
\]
这是对 \(X\) 的一元多项式作首一二次多项式除法所得的唯一展开，系数均为整函数。则有
\[
 \operatorname{ord}_w Q(U(w),w^2)
 =\min(2\operatorname{ord}_z a_0,1+2\operatorname{ord}_z b_0).
\]
特别是初始条件就是两个关于 \(z\) 的精确消失条件。对 \(1\le\ell\le c\sqrt{L/\log s}\)，有更高阶的共同限制
\[
 \min(2\operatorname{ord}_z a_\ell,1+2\operatorname{ord}_z b_\ell)
 \gg_r \frac L{(\ell+1)\log s}.
\]

## 两个分支的计算

写 \(Q^{[j]}=[t^j]Q(X+t,z)\)。由[素数提取](gamma_ein_frobenius_zh.md)，对 \(1\le m\le c\sqrt{L/\log s}\)，有
\[
 \operatorname{ord}_w Q^{[j]}(U(w),w^2)\ge N_m
 =\left\lfloor c_0 L/((m+1)\log s)\right\rfloor,\qquad j\le m.
\]
证明取 \(L/(8(m+1))<p<L/(4(m+1))\)，抽取 \(j\le m\) 阶。前 \(N_m\) 项清分母后高度对数至多 \(s^{0.025}+O_r((m+N_m+1)\log s)\)。先取 \(c_0\) 足够小，再取 \(c\) 足够小，素数乘积可吸收此界且 \(N_m\ge4m\)。换 \(w\) 为 \(-w\) 得同一估计。

把 \(X=A+wBY\) 代入。由链式法则，所得 \(Y\) 多项式在 \(Y=\pm1\) 的前 \(m+1\) 个 Taylor 系数都被 \(w^{N_m}\) 整除。故模 \(w^{N_m}\) 它被 \((Y^2-1)^{m+1}\) 整除，因 \(2\) 在复系数截断环中可逆。又 \(D=w^2 B^2(Y^2-1)\)。用关于 \(Y^2-1\) 的展开唯一性，对 \(\ell\le m\) 得
\[
 2\ell+2\operatorname{ord}_z a_\ell\ge N_m,\qquad
 2\ell+1+2\operatorname{ord}_z b_\ell\ge N_m .
\]
取 \(m=\ell\) 即得。
