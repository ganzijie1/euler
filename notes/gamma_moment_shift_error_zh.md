# 固定有理函数权重无法加快正交逼近的主项

设 \(r_0,\ldots,r_h\in\mathbb Q(X)\) 固定且和为 1，记
\(Z_n=\sum r_i(n)Y_{n+i}\)。若 \(Z_n\) 收敛，则
\[
 \gamma-Z_n\sim4/(\log n)^2 .
\]
这个结论允许权重带符号且无界。

## 证明

令 \(e_n=\gamma-Y_n,\ c_n=\binom{2n}n/4^n\)。对数列定义
\[
 (Te)_n=(n+1/2)(e_{n+1}-e_n).
\]
在生成函数 \(\sum c_ne_n x^n\) 上对应 \((1-x)\partial_x-1/2\)。因此[解析表示](gamma_moment_block_error_zh.md)给出
\[
 \sum_n c_n(T^j e)_n x^n
 =(1-x)^{-1/2}\left(\frac1{2\sqrt x}\frac d{dw}\right)^j
 \Phi(w),\qquad w=\operatorname{atanh}\sqrt x,
\]
其中作用时 \(x=\tanh^2 w\) 也参与求导。接近 \(x=1\) 时，除最高导数项外，每项都含有 \(O(1-x)\) 因子。对每个固定 \(j\)，分部积分给出
\(\Phi^{(j)}(w)\sim(-1)^j(j+1)!w^{-2-j}\)，可对 \(t^j g(t)\) 的指数变换直接计算。故同一割域的系数估计给出
\[
 (T^je)_n\sim4(-1)^j(j+1)!/(\log n)^{j+2}.
\]

由三角性，\(\sum_i r_i(n)e_{n+i}\) 唯一写成 \(\sum_{j=0}^h u_j(n)(T^je)_n\)，其中 \(u_j\) 是有理函数，常数列代入给出 \(u_0=1\)。在所有非零 \(u_j\) 中先取无穷远增长幂次最大者，再取其中最小的 \(j\)。此项严格控制总和。若增长幂次为正则发散，若为零则主项来自 \(u_0\)。这给出断言。

结合[长窗口分母界](gamma_moment_window_zh.md)，当各 \(r_i\) 为整系数多项式时，除任意小正幂数量的例外外，清分母线性式的绝对值至少按 \(\exp(c n\log n)\) 增长。一般有理函数情形这里只断言实误差。
