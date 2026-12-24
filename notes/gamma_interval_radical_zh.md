# 用二项式系数归一化后逼近欧拉常数的指数

写 \(D_N=\operatorname{den}(H_{N^2+N}-H_{N^2})\)，定义
\[
 B_N=\binom{N^2+N}{N},\qquad
 R_N=D_N/B_N,\qquad u_N=R_N^{1/N}>0.
\]
由[平方起点渐近式](gamma_interval_diagonal_zh.md)和 Stirling 公式有
\[
 u_N\to e^\gamma,\qquad
 h(u_N)\to\gamma,\qquad [\mathbb Q(u_N):\mathbb Q]=N\quad(N\text{ 充分大}).
\]
其中 \(h\) 为绝对对数 Weil 高度。

## 分子与分母

记 \(J_N={\rm lcm}(N^2+1,\ldots,N^2+N)\)。由重复因子公式可知
\[
 R_N=C_N/E_N,\quad C_N=J_N/B_N,\quad E_N=J_N/D_N.
\]
两者均为正整数，且 \(C_N\mid{\rm lcm}(1,\ldots,N)\)。具体而言，素数幂 \(h=p^j\le N\) 对 \(C_N\) 的 \(p\) 进赋值的贡献为
\[
 1+\lfloor N/h\rfloor-\lfloor(N^2+N)/h\rfloor+\lfloor N^2/h\rfloor\in\{0,1\}.
\]
由[约分损失](gamma_interval_loss_zh.md)，\(\log E_N=O(N^{6/7}\log N)\)。把 \(R_N\) 约成 \(a_N/b_N\)，就有 \(\log b_N=o(N),\ \log a_N=\gamma N+o(N)\)。于是 \(h(u_N)=N^{-1}\log\max(a_N,b_N)\to\gamma\)。

小于等于 \(\sqrt N\) 的素数对 \(\log a_N\) 贡献至多 \(O(\sqrt N\log N)\)，所以存在 \(p>\sqrt N\) 使 \(v_p(a_N)=1\)。由 Eisenstein 判别，\(b_N X^N-a_N\) 不可约。还得到
\[
 \#\{p>\sqrt N:p\mid a_N\}=(\gamma+o(1))N/\log N,
\]
因为 \(p\le N/\log^2N\) 的对数贡献为 \(o(N)\)，其余的对数一致为 \((1+o(1))\log N\)。

## 算术限制

所有共轭都位于半径 \(u_N\) 的圆上，相位为等距的 \(N\) 分点。若 \(\gamma\) 有理，极限 \(e^\gamma\) 仍为超越数。高度有界和次数趋于无穷本身并不排除这种情形。这里的有理数 \(R_N\) 的普通高度为 \(\exp((\gamma+o(1))N)\)，所以不能直接套用要求固定维数及幂次精度的整数子空间估计。
