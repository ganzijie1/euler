# 用分数幂代换实现单侧分圆作用

沿用[分圆分支](gamma_gregory_pencilorbit_zh.md)的 \(\Delta,D,U_{p,b}\)。若
\[
 \Delta(z)=z\int_I\frac{d\tau(t)}{1-tz}
\]
其中 \(\tau\) 是开区间内部紧区间 I 上的有限符号测度，则 \(\Delta\) 在 1 附近解析。先假设
\[
 \Delta(1)=\Delta'(1)=0.
\]
即实端点和总质量都保持。设每个 Taylor 系数都是二进有限小数。

## 同一变量代换的两个实现

对每个 \(p\ge5,\ b\in\mathbb F_p^\times\)，可取 \(c\in[1/3,2/3]\cap\mathbb Z[1/2]\) 满足 \(c\equiv b\bmod p\)，因为二幂分母可任意大。置
\[
 f_c(z)=1-(1-z)^c,\qquad
 \Delta_c(z)=c(1-z)^{1-c}\Delta(f_c(z)).
\]
则
\[
 \int_0^z\frac{\Delta_c(t)}{(1-t)^2}\,dt=D(f_c(z)).
\]
各奇素数处 \(c\) 为整元，故二项式系数也为整元（由非负整数逼近 c 得出）。因此 \(\Delta_c\) 的 Taylor 系数仍是二进有限小数。代入 \(z=1-\zeta\) 时，二项级数给出 \(\zeta^c=\zeta^b\)。这由 \(|1-\zeta|_p<1\) 及整数指数逼近 c 得出。于是对这一变换后的序列，[局部一阶变化](gamma_gregory_pencilvariation_zh.md)的半值就是 \(U_{p,b}\)。

## 实测度的保持

取复平面割去 \([1,\infty)\) 后的主支。\((1-z)^c\) 的辐角绝对值小于 \(2\pi/3\)，故 \(f_c\) 的像避开原割线。对所有这样的 c 一致有
\[
 \Delta_c(z)=O(\|\tau\|(1-z)^{1+c})\quad(z\to1),\qquad
 \Delta_c(z)=O(\|\tau\||z|^{1-c})\quad(z\to\infty),
\]
其中 \(\|\tau\|\) 是总变差，隐常数可依赖 I。前者来自双零点，后者来自 \(\Delta\) 在无穷远有界。故 \(G(w)=\Delta_c(1/w)\) 是 \([0,1]\) 外的 Cauchy 变换，密度
\[
 k_c(t)=\pi^{-1}\Im G(t-i0)
\]
在左端为 \(O(\|\tau\|t^{c-1})\)，右端为 \(O(\|\tau\|(1-t)^{1+c})\)。端点小圆积分趋零，中间部分由紧性一致控制。[原始密度](gamma_gregory_moment_zh.md)在两端分别与 \(1/(t\log^2t)\)、\((1-t)/\log^2(1-t)\) 等价，所以 \(|k_c|\le C_I\|\tau\|\,d\nu/dt\)。当原扰动充分小时，所有这些变换都保持正性。且 \(\Delta_c(1)=\Delta_c'(1)=0\) 使实端点和总质量仍然保持，两积分均绝对收敛。

## 对轨道论证的含义

由[内部修正](gamma_gregory_moment_zh.md)可取非零且任意小的 \(\tau\) 满足两个零点条件和二进有限小数条件。具体地，先选前两个特殊积分为零且一次普通积分为非零二进有限小数的光滑扰动，再逐次改动高阶矩。由[单侧刚性](gamma_gregory_pencilorbit_zh.md)，对所有充分大的 p，至少有一个这样的变换使 \(U_{p,b}\) 模 \(p^2\) 非零。因而在正测度模型中，即使能实现单侧分圆作用并保持实端点，也不能由实端点相等推出全部一阶局部变化消失。
