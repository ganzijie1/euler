# 把有理中心约到宽度倒数以内

[中心高度程序](verify_gamma_prevost_height.py)给出 \(N=128\) 时 \(\log\operatorname{den}\beta_N\approx11067\)，而 \(-\log h_N\approx84.2\)。直接用中心的最简分母放大误差界会损失过多精度。

令 \(Q_N=\lfloor1/h_N\rfloor\)，在 \(Q_N\) 阶 Farey 序列中取包住 \(\beta_N\) 的两个相邻分数 \(a/b,c/d\)，允许等号。若中心恰为一个节点，可任选一侧。对充分大的 \(N\)，中心在 \((0,1)\) 内，且 \(Q_N\to\infty\)。由[中心角度界](gamma_prevost_angle_zh.md)和 \(bc-ad=1\)，
\[
 |b\gamma-a|\le O(N^{-3/4})+1/d,\qquad
 |d\gamma-c|\le O(N^{-3/4})+1/b .
\]
因此若 \(\min(b,d)\) 无界，则两条独立整数方向的误差能同时趋于零，故 \(\gamma\) 无理。反之若 \(\gamma\) 无理，则两个端点都趋于 \(\gamma\)，因为 \(bd\ge Q_N\)。于是 \(\min(b,d)\to\infty\)。

若 \(\gamma=u/v\) 为既约分数，它最终必是其中一个端点。确实 \(Q_N\ge v\) 后，任何别的节点距离它至少 \(1/(vQ_N)\)，而中心距离它为 \(o(1/Q_N)\)。此时较小分母最终恒为 \(v\)。

[整数交叉乘法检查](verify_gamma_prevost_farey.py)在 \(N=128\) 时给出
\[
 Q_N=3618724514818827928076240559619670316,\quad
 \min(b,d)=505150715618357280434728074729916600 .
\]
这个有限值本身不能证明分母无界。

