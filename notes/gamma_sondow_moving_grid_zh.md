# 固定乘积指数和二幂分母

取 \(J=2^\ell,\ \xi=6\gamma,\ Q=\lfloor J^2/\ell\rfloor\)。沿用[权重和分配](gamma_sondow_masscapacity_zh.md)和[一次窗口](gamma_sondow_linearwindow_zh.md)的固定区间。考虑整数向量 \(b\)，满足
\[
 Q\le B=\sum b_j<2Q,\qquad
 \prod [j(j+1)]^{b_j}=2^J,\qquad JR(b)\in\mathbb Z.
\]
记其最小最大系数为 \(h_J\)。则

* 无条件有 \(h_J\ll J^2\)。
* 若 \(\gamma\) 有理，则由[曲线周期整数子空间定理的二进推论](gamma_sondow_twoblocks_zh.md)得到 \(h_J=J^{2+o(1)}\)。
* 若 \(\gamma\) 无理，则无穷多个尺度上 \(h_J\asymp J\)。

特别地，乘积指数可以预先固定为 \(J\)。尚未无条件得到低于二次的固定幂改进。

## 分母随尺度变化的网格

设 \(D_\ell\) 为正整数，\(D_{\ell+1}/D_\ell\) 为有界正整数。若 \(\xi\) 无理，则无穷多个 \(\ell\) 上 \(\{BD_\ell\xi\bmod1:Q\le B<2Q\}\) 到圆周上任一点的距离至多 \(C/Q\)，这里取集合到点的最短距离。

证明如下。对每个尺度用 Dirichlet 逼近，取 \(1\le q\le Q,\ |qD_\ell\xi-p|\le1/Q\)。若所有充分大尺度都有 \(q<\eta Q\)，记下一组为 \(p',q'\)，令 \(k=D_{\ell+1}/D_\ell\)。则
\[
 |kq'p-qp'|\le kq'/Q+q/Q'<1
\]
只要 \(\eta\) 充分小，因为 \(Q'/Q\) 有界。于是 \(p/(qD_\ell)\) 最终固定，又趋于 \(\xi\)，矛盾。这里需在选取时将 \(p/q\) 约成既约分数，误差界仍成立。因此无穷多个尺度有 \(q\ge\eta Q\)。从 \(B=Q\) 起连续 \(q\) 个点，是一个平移后的完整分母 \(q\) 网格加上至多 \(1/Q\) 的逐点扰动。结论得证。

## 应用

记 \(d_B=\|JB\xi+3J^2\log2\|/J\)。由积分界与权重和分配，
\[
 J^3d_B\ll h_J(B)\ll J+J^3d_B.
\]
上界使用最近的 \(1/J\) 网格点作为有理目标，其分母整除窗口引理所用最小公倍数。权重和范围放宽两倍只改变常数。乘积取对数得 \(h_J(B)\gg |2B\log J-J\log2|/J\gg J\)。

总有 \(d_B\le1/(2J)\)。若 \(\xi=a/v\)，则
\[
 vJd_B\ge\|3vJ^2\log2\|\ge J^{-o(1)}
\]
因为 \(J^2\) 为二幂。这一步使用 OpenAI 的定理。若 \(\xi\) 无理，用 \(D_\ell=J\) 的网格逼近 \(-3J^2\log2\)，得到无穷多次 \(d_B\ll 1/(JQ)\)，从而得到一次界。

同一证明允许将 \(JR(b)\in\mathbb Z\) 改为 \(D_\ell R(b)\in\mathbb Z\)，其中 \(D_\ell=2^{\lceil\log_2\ell\rceil}\)。无理情形仍有无穷多次一次界，有理情形下 \(h_J=J^{3+o(1)}\)。无条件上界为 \(O(J^3/\ell)\)。
