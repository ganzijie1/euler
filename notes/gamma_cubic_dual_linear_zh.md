# 对偶关系在 \(1/R\) 尺度的刚性

[对偶关系](gamma_cubic_dual_zh.md)的结论实际在 \(\eta\le c/R\) 时就成立，其中 \(c>0\) 为充分小的绝对常数。只需在 \([R/4,48R+8]\) 上假设
\[
 \|b+f(n)+\lambda U(n)\|\le\eta
\]
且 \(f\) 完全加性，范数为到最近整数的距离。

## 局部余数相等

用 \(B_m=e_m-e_{m+1}-e_{2m}+e_{2m+2}\)，得到 \(\|\lambda/d_m\|\le4\eta\)，其中 \(R\le m\le24R+3\)。写
\[
 \lambda=k_m d_m+t_m,\qquad k_m\in\mathbb Z,\quad
 |t_m|\le4\eta d_m\ll c R^2.
\]
按[三次分母分组](gamma_cubic_blocks_zh.md)，每组二叉边两端的分母有 \(\gg R^2\) 的公因子。因此同一条边上两余数之差为该公因子的整数倍，其绝对值又比该公因子小，故为零。每组得到公共余数 \(t^{(m)}\)，满足 \(\lambda-t^{(m)}\in D_m\mathbb Z\)。相邻两组的最小公倍数又共享 \(\gg R^3\) 的因子，故全体余数均相同，记为 \(t\)。

由叶层的连续因子覆盖，\(2L_{2R}\mid\operatorname{lcm}_m d_m\)，故 \(t\equiv\lambda\bmod 2L_{2R}\)。先得到 \(|t|\ll R^3\eta\)。

## 再节省一个 \(R\)

取 \(N=\lceil R/4\rceil\)，用 \(v=e_N-2e_{2N}+e_{4N}\)，得 \(\|t U(v)\|\le4\eta\)。又 \(U(v)=-(3/64+o(1))N^{-2}\)，所以 \(|tU(v)|\ll c\)。取 \(c\) 足够小，最近整数只能为零，于是
\[
 |t|\ll R^2\eta.
\]
余下按[原证明](gamma_cubic_dual_zh.md)用二次幂即可得到
\[
 \|b+t\gamma\|+\max_{1\le n\le2R}\|f(n)+t\log n\|\ll\eta\log R .
\]
