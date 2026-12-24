# 保留符号后的积分及 Laguerre 平方下界

取[统一中心](gamma_openai_gammapolesunit_zh.md)的有理组合，满足
\(\sum_m c_m A_m(t)=t^{n-1}\sum_m d_m A_m(t)\)。
因各 \(A_m\) 次数为 \(m-1\)，给定有限个有理 d 总有唯一有限支撑 c。令
\[
 P(u)=\sum_{m\ge1} d_m u^{m-1}/m!,\qquad
 f(u)=1-u+u\log u.
\]
代入 \(t=1\) 及提取 n 阶系数得
\[
 \sum_m c_m E_{m,n}=\sum_m d_m E_{m,1}
 =\int_0^\infty e^{-u}f(u)P(u)\,du
 =\sum_m d_m(H_m-1+1/m)-\gamma\sum_m d_m.
\]
若 P 非负且非零，积分严格为正。

令 \(S=\sum_{j=0}^r s_j L_j\)，标准 Laguerre 多项式按 \(e^{-u}du\) 正交归一，\(s_r\ne0\)。若 \(P=S^2\)，则
\[
 \int_0^\infty e^{-u} f(u) S^2\,du\ge
 \frac{(r+1)^2s_r^2}{4r+8}.
\]
因为 \(f(u)\ge (u-1)^2/(2(1+u))\)，可在 1 附近用二阶积分余项和 \(f''=1/u\) 直接得到全区间不等式。用 Cauchy 不等式测试 \(L_{r+1}\)，内积
\(\langle (u-1)S,L_{r+1}\rangle=-(r+1)s_r\)，另一侧 \(\int (1+u)L_{r+1}^2e^{-u}du=2r+4\)。因此整数 Laguerre 系数的平方或此类平方和无法提供趋零积分。一般非负多项式的系数约束较弱，仍有余地。
