# 用相邻最佳逼近改进首项指数

沿用[逐次极小值](gamma_harmonic_minima_zh.md)，令 \(A=33/16\)，\(\alpha=\log2,\beta=\gamma^j\)。如果 \(1,\alpha,\beta\) 有理线性无关，则
\[
 \limsup_t b_1(t,j)\ge \frac{77-\sqrt{2029}}{40}.
\]
用到的算术条件是 \(\alpha\) 的无理性指数为 2，见[曲线周期整数子空间定理](https://github.com/openai/math/blob/2c4c41bc28c6b9ea621a8ca587988cfff55c269c/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean#L172-L184)。

假设上极限小于右侧，取两者之间的 \(h>3/4\)。置
\[
 a=A-1+h,\qquad b=h,\qquad l=A+2-h.
\]
则对每个充分大的实数 \(X\) 有非零整数三元组满足
\[
 |u|\le X^a,\quad |v|\le X^b,\quad |u\alpha+v\beta-w|\ll X^{-l}.
\]
这是因为在 \(V=2^{16t}\) 的各尺度上按假设可得上述估计，常数由 \(h\) 的严格余量吸收，再取不超过 \(X\) 的最大尺度。

按高度 \(\max(|u|^{1/a},|v|^{1/b})\) 排列齐次线性型绝对值严格下降时的最佳逼近，记为 \(x_i=(u_i,v_i,w_i)\)，高度 \(X_i\)，误差 \(L_i\)。于是 \(L_i\ll X_{i+1}^{-l}\)，相邻两项独立。充分大时不能有 \(v_i=0\)，否则 \(L_i\gg X_i^{-a-o(1)}\) 与 \(l>a\) 矛盾。又必有无穷多个连续三项独立。否则尾部在某个固定有理平面内，线上误差形式在该平面整数基下为两个有理线性无关的实数。相邻两个基坐标行的非零整数行列式绝对值至多为 \(O(X_{i+1}^a L_i)\)，因可用误差列替换一列，矛盾。

对 \(X=X_i,\ Y=X_{i+1}\)，用两行消去 \(\beta\) 得
\[
 |(u_iv_{i+1}-u_{i+1}v_i)\alpha-(w_iv_{i+1}-w_{i+1}v_i)|\ll Y^{b-l}.
\]
首个系数非零，否则由误差趋零知两行成比例。其绝对值至多 \(2Y^a X^b\)，因 \(a\ge b\)。故
\[
 Y^{l-b-a-o(1)}\le X^b .
\]
再取 \(x_{i-1},x_i,x_{i+1}\) 独立的下标。用误差列替换最后一列并展开，
\[
 1\le|\det(x_{i-1},x_i,x_{i+1})|\ll X^{-l}Y^a X^b .
\]
合并得到 \((l-b-a)(l-b)\le ab\)，即
\[
 3(1-h)(A+2-2h)\le h(A-1+h).
\]
这与所选 \(h\) 小于相等时的较小根矛盾。

## 反幂检验的指数

上述连续三项论证只用 \(a\ge b>0,\ l>a\)，对这些参数均有 \((l-b-a)(l-b)\le ab\)。若 \(l\le b+a\) 不等式自动成立。特别是 \(a=b=1\) 时必须有 \(l\le(3+\sqrt5)/2\)。

因此在[短调和数检验](gamma_harmonic_reciprocal_short_zh.md)中可以取
\[
 0<\epsilon<\sqrt5-2 .
\]
事实上对有理线性无关的那组，取 \(A>(1+\sqrt5)/2\)，令 \(U=\lfloor V^A\rfloor,\ V=2^s\)。如果所有充分大的尺度上都有 \(|u|\le V\) 的抽屉解，则对所有充分大的实数 \(X\) 均有高度不超过 \(X\)，误差为 \(O(X^{-1-A})\) 的非零线性型。此处取 \(a=b=1,l=1+A\)，与上界矛盾。故无穷多尺度可取 \(u>V\)。原来的整数倍构造给出任意 \(\epsilon<1/(2A+1)\) 的命中。令 \(A\) 逼近上述下限即得结论，成批命中的指数范围也相应提高到 \(0<\rho<\sqrt5-2-\epsilon\)。
