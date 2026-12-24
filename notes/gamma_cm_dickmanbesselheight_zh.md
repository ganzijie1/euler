# 固定参数的逐次分母下界

沿用[重根检验](gamma_cm_dickmanbesselroots_zh.md)，固定正整数 x。采用[预印本 2612.00136 定理 2](https://hexagonmath.org/pdf/2612.00136v1#page=4)及该文列出的两项输入。则
\[
 \liminf_{m\to\infty}\frac{\log\operatorname{den}(r_m(x))}{m\log m}\ge\frac23,\qquad
 \limsup_{m\to\infty}\frac{\log g_m}{m\log m}\le\frac43.
\]
两式都只对固定 x 成立。

取 \(I(xz^2),S(xz^2)\)。作为 z 的函数两者是有理系数 E 函数。偶指标的指数展开系数是 \(\binom{2j}j x^j\) 与其乘以 \(H_j\)，奇指标为零，公分母及系数大小至多指数增长，微分方程见[展开](gamma_cm_dickmanharmonicrec_zh.md)。写 \(r_m=p_m/q_m\) 为既约分数。由截断后所有遗漏项的正性，
\[
 0<q_m S(x)-p_m I(x)
 =q_m\sum_{j>m}(H_j-r_m)x^j/(j!)^2
 \le q_m\exp(-2m\log m+O_x(m)).
\]
定理 2 对每个非零线性形式适用，且 1 和两个函数值的张成维数至多 3。因为 \(p_m=O_x(q_m)\)，左端至少为 \(c_{x,\epsilon}q_m^{-2-\epsilon}\)。比较后令 \(\epsilon\to0\) 即得第一式。第二式由 \(A_m\le (m!)^2 I(x)\) 及 \(q_m\mid\operatorname{lcm}(1,\ldots,m) A_m/g_m\) 得到。

## 邻近下标

不借助外部度量也有
\[
 \log q_m+\log q_{m+1}\ge 2m\log m-O_x(m),
\]
因两有理数严格递增且相差至多上述尾界。更一般，对任意 \(n>m\)，可用 \(q_n\) 替换第二项。因此每个固定 \(\delta>0\) 下，所有充分大的区间 \([M,(1+\delta)M]\) 中，分母小于 \(\exp((1-\delta)M\log M)\) 的下标至多一个。

定理 2 中常数对 x 的依赖尚未估计，不能直接用于 \(x\to\infty\) 时逼近 \(\gamma\) 的构造。
