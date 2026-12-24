# 在两个端点同时取任意有限阶对数矩

沿用[一阶域交](gamma_ein_jumpintersection_zh.md)的 \(t,\lambda_i,K,Z\)。对 \(x>0\) 定义
\[
 F_h(x)=\sum_{n\ge1}\frac{(-1)^{n-1}x^n}{n!n^h},\qquad
 V_h(x)=\int_x^\infty e^{-u}\frac{(\log(x/u))^{h-1}}{(h-1)!}\frac{du}u.
\]
给定 \(d\ge1\)，令 \(\mathcal L_d\) 由 \(\overline{\mathbb Q}(t)\) 加入 \(e^{\lambda_i t}\) 及每个尺度上 \(1\le h\le d\) 的 \(F_h,V_h\) 生成。写
\[
 k_d=\overline{\mathbb Q}\big(\log(\lambda_i/\lambda_1),\,\zeta(j)\ (2\le j\le d)\big).
\]
则
\[
 \mathcal L_d\cap K=k_d(t,Z),\qquad
 \mathcal L_d\cap\mathbb C=k_d.
\]
这些生成元中满足无穷远正则奇异方程的全部有理表达式仍恰为 \(k_d(t)[Z]\)。

## 常数项

将 \(F_h\) 按 \(w^{h-1}\) 求和得到 \(\int_0^1 (1-e^{-xv})v^{-1-w}dv\)。先取 \(-1<\Re w<0\) 合并积分，再延拓到零点，得
\[
 1+\sum_{h\ge1}(F_h(x)-V_h(x))w^h=x^w\Gamma(1-w).
\]
右边的对数为 \((\log x+\gamma)w+\sum_{j\ge2}\zeta(j)w^j/j\)，由 Gamma 乘积逐项展开得到。因此到 \(d\) 阶时可以双向恢复 \(Z\)、各对数比和 \(\zeta(2),\ldots,\zeta(d)\)。

## 无穷远

将 \(V_h(\lambda_i t)\) 作系数在 \(K\) 上的可逆三角变换，可换成
\[
 J_{i,h}(t)=\int_t^\infty e^{-\lambda_i v}(\log v)^{h-1}\frac{dv}{v}.
\]
若这些原函数在 \(K(e^{\eta_j t})\) 上代数相关，按[多尺度论证](gamma_ein_jumpfield_zh.md)比较某个指数频率，会得到
\[
 b'-\lambda_i b=P(\log t)/t,\qquad b\in K,\quad P\in\mathbb C[X]\setminus\{0\}.
\]
若 \(P\) 次数为 \(m\)，绕行求 \(m\) 次差，右边变成非零常数除以 \(t\)，已证不可能。故各 \(V_h\) 连同指数基在 \(K\) 上联合代数独立。由常数项计算及一阶域交的论证即得结论。

特别在 \(\lambda_1=1\) 的单个尺度上，全部有限阶对数矩允许读出每个 \(\zeta(j)\)，但圆周延拓对它们和有理数的作用相同。要从这里排除 \(\gamma\in\mathbb Q\)，仍须把 \(Z\) 的非零平移合法地作用于特化关系。
