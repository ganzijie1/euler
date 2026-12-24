# 可用二元有理型计算的单步下降

沿用[正系数升阶](gamma_prevost_order_zh.md)中的 \(B_{N,m},D,d_{N,m}\)，定义
\[
 U(F)=\int_0^1 F(x)x^{-1/2}dx,\qquad u_{N,m}=U(B_{N,m}).
\]
每个 \(u_{N,m}\) 为正有理数。取满足全部对数约束并实现 \((S,A)\) 的 \(F=\sum_m z_m B_{N,m}\)，令
\[
 r_N(S,A)^2=\min\sum_m (u_{N,m}/d_{N,m}) z_m^2.
\]
设 \(\tau_N\) 为 \(r_N\) 的第二相继极小值。

## 两侧界

有
\[
 \frac{|S\gamma-A|}{\sqrt{U(D)}}\le r_N(S,A)\le\sqrt{U(D)}\,p_N(S,A).
\]
右侧用 \(\sum u_{N,m}d_{N,m}=U(D)\)。左侧由 Cauchy 不等式及 \(0<J(B_{N,m})\le u_{N,m}\) 即得。证明后者，取 \(g(x)=1/(1-x)+1/\log x\)。当 \(m=0\)，由 \(0<g(x)\le1\) 得证。对 \(m\ge1\)，[Stieltjes 表示](gamma_jacobi_log_zh.md)给出
\[
 \frac{(-1)^m g^{(m)}(x)}{m!}\le\int_0^\infty
 \frac{dt}{\pi^2(x+t)^{m+1}}=\frac{x^{-m}}{\pi^2 m}
 \le\frac{\binom{2m}m}{4^m} x^{-m-1/2}.
\]
最后一步由中心二项系数至少为平均值得到。分别对 \(g\) 与 \(x^{-1/2}\) 分部积分 \(m\) 次即可。边界项在零点为 \(O(x^{N-m+1/2})\) 或更小。

## 升阶保持递减

设 \(T_{jm}\) 是将第 \(N\) 层系数升到下一层的非负矩阵，则 \(d'=Td,\ u=T^t u'\)。于是
\[
 \sum_j u'_j\frac{((Tz)_j)^2}{d'_j}
 \le\sum_j u'_j \sum_m T_{jm}\frac{z_m^2}{d_m}
 =\sum_m u_m\frac{z_m^2}{d_m}.
\]
因而 \(r_N,\tau_N\) 均单调不增。若 \(\gamma\) 有理，左侧界使 \(\tau_N\) 有正下界，相邻比值趋于一。若无理，右侧界及[连分数子列](gamma_prevost_order_zh.md)给出 \(\tau_N\ll N e^{-1.5\cdot10^{-7}N}\) 无穷多次。因此
\[
 \gamma\notin\mathbb Q\iff
 10^{14}\tau_{N+1}^2<9999999^2\tau_N^2
 \quad\text{对无穷多个 }N.
\]

## 有限检查

[计算程序](verify_gamma_prevost_order.py)以 \(d_m/u_m\) 加权约束矩阵的 Gram 型。每行的公共符号不改变外积。用有理数取逆和二元 Gauss 约化后，用整数比较平方。运行参数 128 时，从第 3 层到第 128 层，125 个相邻步骤均通过。以下仅列近似值。

| \(N\) | \(\tau_N\) | \(\tau_N/\tau_{N-1}\) |
|---|---:|---:|
|16|0.0450272|0.951917|
|32|0.000208165|0.716926|
|64|\(2.977\cdot10^{-9}\)|0.393515|
|96|\(7.229\cdot10^{-14}\)|0.997031|
|128|\(8.531\cdot10^{-19}\)|0.482240|

单调递减允许比值趋于 1。尚未证明上面的严格比例能在任意大尺度再次出现。

