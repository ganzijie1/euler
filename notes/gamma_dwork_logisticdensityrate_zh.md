# 正奇数对数矩逼近的幂次速度

在[完备性](gamma_dwork_logisticdensity_zh.md)的记号下，存在绝对常数 \(\eta>0\)，使
\[
 \operatorname{dist}_{L^2(w)}(u_0,\operatorname{span}_{\mathbb R}
 (u_1,u_3,\ldots,u_{2N-1}))=O(N^{-\eta}).
\]

取与这些正奇数阶函数垂直的单位实偶函数 h。记 \(f=hw\log Z,\ g=Zf,\ G(s)=e^{s/2}\widehat f(s)\)，则 \(G'\) 的前 N 个偶次系数为零。下面用偶乘子 \(m(s)=1/\cosh(\delta s)\) 定义算子 T，令 \(v=Tg\)。这里 \(\delta>0\) 是充分小的固定常数。

## 平滑后保持正性

置 \(\rho(t)=Z\log Z/(\overline Z\log\overline Z)\)，则 \(g=\rho\overline g\)，且前篇的辐角估计给 \(\Re(Z\rho)\ge1/2\)。将共轭变量替换成 \(1-Z\)，可知 \(\rho,Z\rho\) 都在 \(|\Im t|<1/4\) 全纯且导数有界。无穷远处这一点由 \(|Z|\asymp |t|\) 和两个对数模均与 \(\log|t|\) 同阶直接得到。

若 a 在此带内全纯且导数有界，则
\[
 \|[T,a]q\|_2\le C_a\delta\|Tq\|_2 .
\]
令 \(v_0=Tq\)，先对 Fourier 变换光滑紧支撑的 q 计算。写 \(S_\pm v_0(t)=v_0(t\pm i\delta)\)，故
\(q=(S_++S_-)v_0/2\)，而 \(TS_\pm\) 对应乘子 \(m(s)e^{\pm\delta s}\)，范数至多 2。将 \(a(t)S_\pm v_0(t)\) 写成
\(S_\pm(a(\cdot\mp i\delta)v_0)(t)\) 即得
\[
 [T,a]q=\tfrac12\sum_\pm TS_\pm((a(\cdot\mp i\delta)-a)v_0).
\]
移线由快速衰减与 a 至多线性增长保证。对 \((1+|t|)q\in L^2\) 可用 Fourier 侧一阶 Sobolev 范数逼近，因 m 和其导数有界。

应用于 \(q=\overline g\)。由
\(Z[T,\rho]q=[T,Z\rho]q-[T,Z](\rho q)\)，
及 \(T\overline g=\overline v,\ \rho q=g\)，得
\[
 \|Z(v-\rho\overline v)\|_2\ll\delta\|v\|_2,\qquad
 \Re\int Z v^2\ge\tfrac14\|v\|_2^2.
\]

## 由前 N 个消失阶控制低频

令 \(U=e^{s/2}\widehat v=m G'\)，则 U 的偶部在零点至少消失 \(2N\) 阶。取固定窄带 \(|\Im s|<1\)。在此带内 \(\widehat g\) 及导数一致有界，故 U 的偶部除以 \(\cosh s\) 后一致有界。用保角映射 \(\tanh(\pi s/4)\) 和 Schwarz 引理，在实轴 \(|s|\le R=\tfrac14\log N\) 上，U 的偶部及其导数至多 \(O(\exp(-c\sqrt N))\)。导数估计可在半径 \(1/4\) 的圆上先用 \(1-|\tanh(\pi s/4)|\gg e^{-\pi|\Re s|/2}\)，再用 Cauchy 公式。

于是
\[
 2\pi\int Z v^2\,dt=\int U'(s)U(-s)\,ds=O(e^{-2\delta R}).
\]
确实，中央段中仅取奇部时被积函数是奇函数，其他项由偶部估计及 \(U,U'=O(e^{R/2})\) 控制。两侧尾段用
\(\widehat v,\widehat v'=O(e^{-\delta|s|})\)
直接估计。故 \(\|v\|_2\ll e^{-\delta R}\)。

最后 \(\int f=\int g/Z\)，其中 \(1/Z=\int_0^\infty e^{-s/2}e^{-ist}ds\)。代入
\(\widehat g(-s)=\cosh(\delta s)\widehat v(-s)\) 并用 Cauchy–Schwarz 即得
\(|\int f|\ll\|v\|_2\)。因此可取 \(\eta=\delta/4\)。
