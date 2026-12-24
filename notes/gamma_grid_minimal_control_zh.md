# 最小分母与有理实极限的对照

令 \(Q=L_d,\ u_j=(-1)^{j-1}\binom dj Q/j\)。同一前向求导公式作用于 \(\log(1+x)\) 给出
\[
 R_d=\sum_{j=1}^d u_j\log(1+j/Q),\qquad
 1-R_d=\int_0^1\prod_{j=1}^d\frac{jt}{Q+jt}\,dt .
\]
公式来自 \(\log(1+x)/x=\int_0^1(1+tx)^{-1}dt\)，对简单分式在 \(j/Q\) 插值到零即可。因而
\[
 0<1-R_d\sim\frac{d!}{(d+1)Q^d}=\exp(-d^2+o(d^2)).
\]
若用实 Gamma 递推将每项写成
\(\log\Gamma(2+j/Q)-\log\Gamma(1+j/Q)\)，则[局部规则](gamma_polynomial_cm_zh.md)在 \(1+j/Q\) 为 \(p\) 进单位或绝对值大于 1 时给出 \(\log_p(1+j/Q)\)，绝对值小于 1 时给零。二者都在 \(p\mathbb Z_p\) 中。直接对有理数取 Iwasawa 对数也得到相同的模 \(p\) 结论。

还可取
\[
 Y_d=R_d+\sum_{j=1}^d u_j
 (\log\Gamma(1+2j/Q)-2\log\Gamma(1+j/Q)).
\]
记 \(B(s)=-\sum u_j\log\Gamma(1+sj/Q)\)。由 Weierstrass 乘积
\[
 B(s)=s\gamma-s\int_0^1\sum_{n\ge1}\frac1n
         \prod_{j=1}^d\frac{sjt}{nQ+sjt}\,dt .
\]
所以 \(Y_d=R_d-B(2)+2B(1)\) 满足
\(Y_d-1\sim 2^{d+1}d!/((d+1)Q^d)\)。
对每个 \(5\le p\le d\)，因 2 可逆，\(B(2)\) 的模 \(p\) 值等于 \(2B(1)\) 的模 \(p\) 值。这里用各指数乘节点为整数及[分母判据](gamma_grid_minimal_residue_zh.md)。故 \(Y_d\) 的局部表达式仍模 \(p\) 为零。

这些实极限都为 1。可见即使包含真实的 Gamma 函数、同一个最小分母、整数指数与同阶实精度，仍不足以把有理极限传递到局部表达式。两例都允许使用移位到 2 附近的 Gamma 值或有理对数。若严格要求全部参数靠近 1 且保留非零的一阶矩，它们不能排除那种更窄的传递。
