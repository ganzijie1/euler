# 反射公式在 1 附近的极限

沿用[反射公式](gamma_ein_double_trace_zh.md)。写 \(\theta=\pi/3,\ \zeta=e^{i\theta}\)。定义
\[
 A(u)=2f(e^u)-f(\zeta e^u)-f(\bar\zeta e^u).
\]
在有界实区间上一致有 \(m^{-1}V_m(e^{u/m})=A(u)+O(1/m)\)。这里 \(r_\pm\) 在 \(t=1\) 趋于 \(\zeta,\bar\zeta\)。因指数积分在零点取零，在无穷远时对数与常数项恰好消去，\(A\) 左侧有 \(O(e^u)\) 界，右侧有 \(O(e^{-e^u/2}/e^u)\) 界。

对 \(\Re s>0\)，代入 \(x=e^u\)，用 \(E_1(z)=\int_1^\infty e^{-tz}\,dt/t\) 可得
\[
 \int_{\mathbb R} e^{su} A(u)\,du
 =\frac{2\Gamma(s)}s(1-\cos(\theta s)).
\]
左侧在 \(\Re s>-1\) 全纯。右侧在 0 的展开为
\(\theta^2(1-\gamma s+O(s^2))\)，故
\[
 \int_{\mathbb R} A(u)\,du=\pi^2/9,\qquad
 \int_{\mathbb R} u A(u)\,du=-\gamma\pi^2/9.
\]

## 二阶展开中的常数

令 \(c_+=1/2-i/(2\sqrt3)\)，\(c_-=\bar c_+\)。对 \(r_\pm\) 作对数微分可知
\((d/dv)\log r_\pm(e^v)|_{v=0}=c_\pm\)。由 \(z f'(z)=1-e^{-z}\) 得
\[
 B(u)=f(e^u)-u+u\big(c_+e^{-\zeta e^u}+c_-e^{-\bar\zeta e^u}\big),
 \qquad V_m(e^{u/m})=m A(u)+B(u)+O_u(m^{-1}).
\]
实际在 \(|u|\le m\log(3/2)\) 上，余项绝对值为
\[
 O\left(\frac{u^2}m
 \begin{cases}
 e^u,&u\le0,\\
 (1+e^u)e^{-e^u/3},&u\ge0 .
 \end{cases}\right)
\]
这是因为两根的实部至少为 \(1/3\)，且正半轴上两项对数之和为 \(2u+v\)，二阶导数消去。负半轴用 \(f\) 的级数及链式法则即可。

写 \(H(u)=\mathbf1_{u>0}\)，则 \(B-\gamma H\) 两侧可积。对小的正实数 \(s\) 有
\[
 \int_{\mathbb R}e^{su}(B-\gamma H)(u)\,du
 =\frac{\Gamma(s)}s+\frac{\gamma}s+
 \frac d{ds}\left[\Gamma(s)\left(\cos(\theta s)-\frac{\sin(\theta s)}{\sqrt3}\right)\right].
\]
这里 \(f(e^u)-u=E_1(e^u)+\gamma\)。用 \(\Gamma(s)=1/s-\gamma+(\gamma^2/2+\pi^2/12)s+O(s^2)\) 取极限得
\[
 C=\int_{\mathbb R}(B-\gamma H)(u)\,du
 =\gamma^2+\pi^2/9+\gamma\pi/(3\sqrt3).
\]

因此对任意二次连续可微的紧支撑测试函数 \(\phi\) 有
\[
 \int_{\mathbb R}V_m(e^v)\phi(v)\,dv
 =\gamma\int_0^\infty\phi(v)\,dv+\frac{\pi^2}9\phi(0)
 +\frac{C\phi(0)-\gamma(\pi^2/9)\phi'(0)}m+O_\phi(m^{-2}).
\]
在 \(|v|\le\log(3/2)\) 中换元 \(u=mv\) 后用以上余项和 Taylor 公式。远离中心处由正实轴估计可知相应误差按指数或更快衰减。

该积分比值由 Gamma 函数在 0 的展开给出。单独使用这个等式仍需证明两个积分没有非平凡有理线性关系。
