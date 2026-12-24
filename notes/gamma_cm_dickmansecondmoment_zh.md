# 小范数整数多项式的第二个积分

沿用[正矩](gamma_cm_dickmanround_zh.md)中的 \(A,B,\mathcal L\)，再记
\[
 C(U)=\int_0^1U(t)dt,\qquad G=eE_1(1).
\]
对 \(\varepsilon=\|\mathcal LU\|_\infty\) 有
\[
 |C(U)-B(U)G|\le 4\varepsilon.
\]
事实上 \(\int U_*=G\)，由[积分解](gamma_cm_dickmanclosure_zh.md)，写 \(X=1/t\)，有
\[
 |U(t)-B(U)U_*(t)|\le\varepsilon X e^{-X}\int_1^X e^v\,dv/v .
\]
在 \(v\ge X/2\) 时上界贡献至多 \(2\varepsilon\)，其余至多 \(X e^{-X/2}\varepsilon\)。

若 \(\gamma\in\mathbb Q\)，则 \(G=e(\operatorname{Ein}(1)-\gamma)\) 是无理的有理系数 E 函数值。由[取值独立性](gamma_ein_value_orbit_zh.md)及 [Chudnovsky、Fischler、Rivoal 定理 1 的单函数情形](https://hexagonmath.org/pdf/2612.00136v1#page=3)，任意 \(\eta>0\) 有
\[
 D^{2+\eta}\varepsilon |B(U)|^{1+\eta}\gg_\eta1,
 \qquad D=\operatorname{den} C(U),\quad B(U)\ne0.
\]
这里 U 为整系数多项式。用 \(D C(U)\) 逼近 \(DB(U)G\) 即得。

## 固定比例的最小有符号误差

假定 \(\gamma=p/q\) 既约，取固定 \(L>3/2,\ n=\lfloor k^L\rfloor\)。当 \(A(U)=p k!,\ B(U)=q k!\) 时，次数至多 n 的整数多项式满足
\[
 \log\min_U\|\mathcal LU\|_\infty=-(2L-2+o(1))k\log k.
\]
下界由[端点整除](gamma_cm_dickmanjetround_zh.md)得到。若消失阶为 s，则 \(s!\mid qk!\)，所以大 k 时 \(s\le k\)。第 s 个 Taylor 系数是非零整数，高阶 Markov 界给出
\(\varepsilon\ge(s!)^2/(2(n+1)^2)^s\)，足够推出下界。

上界先取 [增长阶数笔记](gamma_cm_dickmangrowing_zh.md) 的实逼近，匹配 \(qk!U_*\) 的两端至 k 阶以及 A。因为 \(n^{2/3}/(k\log k)\to\infty\)，误差及一阶导数可小于任意固定 \(k^{-Ck}\)。两端 Taylor 数据全为整数。

取 \(J=4k,\ m=\lfloor n/(4J+4)\rfloor\)。用[区间证书](gamma_cm_dickmaninterval_zh.md)中的 W，\(W(x)\ll(1+m^2 x)^{-1}\)。将左端 k 以后的系数直至 J 依次调至整数，每步用绝对值不超过 1 的倍数乘
\(t^j(1-t)^{J+1} W(t)^J\)。
右端交换 t 和 \(1-t\)。每个修正项次数小于 n，且范数至多
\(e^{O(k)}m^{-2j}\le e^{O_L(k)} k^{-(2L-2)k}\)。
用 \(t^{J+1}(1-t)^{J+1}\) 调回 A 再损失 \(e^{O(k)}\) 因子。最后保留端点系数和 A 做整数舍入，误差为 \(O(n^3)(O(J/n))^J\)，对数主项是 \(-4(L-1)k\log k\)。合并即得上界。

因此在此有理性假设下，任何达到最优对数主项的解都满足
\[
 \log\operatorname{den} C(U)\ge (L-3/2-o(1))k\log k.
\]
该估计来自前述 E 函数度量，让 \(\eta\) 趋零即可。直接由次数得到的分母上界对数为 \(O(k^L)\)，仍然容许这个下界。
