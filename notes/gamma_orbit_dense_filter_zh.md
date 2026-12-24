# 任意节点上消去倒数偶次矩

设 \(s\ge2,\ 1\le n_1<\cdots<n_s=N,\ x_i=n_i^2\)。权重满足
\[
 \sum w_i=1,\qquad\sum w_i\log x_i=0,\qquad
 \sum w_i x_i^{-j}=0\quad(1\le j\le s-2).
\]
则有唯一实解。置 \(Y=\sum_i w_i(H_{n_i}-1/(2n_i))\)，有绝对常数 \(c>0\) 使
\[
 \gamma-Y\ge \exp(-c s(1+\log(N/s))).
\]

## 通分与符号

由总质量和倒数矩条件，
\[
 V(t)=\sum_i\frac{w_it}{t+x_i}
 =\frac{t^{s-1}(t+C)}{\prod_i(t+x_i)}.
\]
反过来每个实数 \(C\) 由部分分式确定一组这样的权重。对数和等于
\[
 \int_0^\infty\left(\frac1{1+t}-\frac{V(t)}{t}\right)dt.
\]
这是 \(C\) 的严格递减仿射函数。在 \(C=x_s\) 时，
\(V(t)/t=(t+x_1)^{-1}\prod_{i=2}^{s-1}t/(t+x_i)\le (1+t)^{-1}\)。
故唯一解满足 \(C\ge x_s\)，等号仅在 \(s=2,n_1=1\) 时成立。利用[正积分](gamma_orbit_dyadic_filter_zh.md)有
\[
 \gamma-Y=\int_0^\infty \frac{V(t)}{t(e^{2\pi\sqrt t}-1)}dt.
\]
取 \(s^2\le t\le2s^2\)，此时 \(V(t)\ge (1+N^2/s^2)^{1-s}\)，即得结论。特别地 \(s=o(N)\) 时误差不可能小于 \(\exp(-\epsilon N)\) 对任意固定 \(\epsilon>0\) 及充分大 \(N\) 成立。

## 保留最高节点的素数

另一种情形是所有节点都在 \([N-H,N]\)，\(H=o(N/\log N)\)，权重仍假设为有理数。此时
\[
 \log\operatorname{den}(Y)=(1+o(1))N.
\]
确实由留数公式
\[
 w_i=\frac{x_i^{s-2}(x_i-C)}{\prod_{j\ne i}(x_i-x_j)} .
\]
分母中所有 \(|n_i-n_j|\) 的乘积整除 \(H!\)，所有 \(n_i+n_j\) 的乘积整除 \(\prod_{l=2N-2H}^{2N}l\)。故这些线性式有对数高度 \(O(H\log N)\) 的公共分母及同样高度的整数系数。由有理权重的对数关系，所有 \(\sum_i w_i v_p(n_i)=0\) 同时成立。至少一行在 \(C\) 上的系数非零，因为对数行严格递减。用它解出 \(C\)，于是全体权重有对数高度 \(O(H\log N)\) 的公分母。又 \(Y-H_N\) 只需再乘 \(2\prod_{l=N-H}^N l\) 即可清分母。由 \(\log\operatorname{den}(H_N)\sim N\) 即得结论。最后这个调和数分母估计也可按[大素数分组](gamma_floor_ein_mass_zh.md)证明，将每组的 \(D_j\) 换为正数 \(H_j\) 即可。

## 最高两个节点相距较远

若权重为有理数，\(s^2\log N=o(N)\)，且 \(n_{s-1}\le(1-\delta)N\) 对固定 \(0<\delta<1/2\) 成立，则
\[
 \log\operatorname{den}(Y)\ge(\delta-o(1))N.
\]
事实上将对数行拆成各素数的赋值行，可用其中一行补足满秩，否则对数行也不能补足。选出的方阵按列乘 \(x_i^{s-2}\) 后为整数，Cramer 公式给出公分母和整数分子的对数高度 \(O(s^2\log N)\)。最高权重非零，因为 \(C>x_s\)。清掉权重分母后，每个 \((1-\delta)N<p<N\) 的素数只可能在最后节点的 \(1/p\) 项中出现。删去整除最高权重整数分子的素数，损失的对数和为 \(o(N)\)，即证。
