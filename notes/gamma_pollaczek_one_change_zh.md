# 非负整数系数与仅一次变号仍能达到最近格点

取 \(m=2^s,\ d=m-1,\ M=2\operatorname{lcm}(1,\ldots,2d+1),\ g=\gcd(1+s,2s)\)。用[双尺度格](gamma_pollaczek_pair_grid_zh.md)中的 \(A\)，记
\[
 \rho(t)=sw(t/4)-(s-1)w(t),\qquad
 Y=\gamma-A=\int_0^\infty\frac{\rho(t)}{m^2+t}\,dt.
\]
对充分大的 \(s\)，存在 \(Q=\sum_{j=J}^d u_j C_j\)，其中
\[
 J=s+\lceil4\log_2 s\rceil,\qquad u_j\in\mathbb Z,\quad
 0\le u_j\ll j^{10},
\]
使得 \(\mathcal L_\rho(Q')=\int Q'\rho\) 恰为 \(Y\) 在 \((g/M)\mathbb Z\) 中的最近格点。相应余项 \(1-(m^2+t)Q'(t)\) 在正半轴恰有一次变号。

## 截掉低次项

写 \(z_j=(1+s(2j+1))/b_j=\mathcal L_\rho(C_j')\)，其中 \(b_j=2j(2j+1)\binom{2j}j\)。则 \(J\le j\le d\) 的 \(z_j\) 已生成整个格。对每个 \(p\le2d+1\) 的奇素数，令 \(q\) 为不超过 \(2d+1\) 的最大 \(p\) 幂，则 \(q>\sqrt{2d+1}\)。取 \(j=(q-1)/2\ge J\) 即知 \(Mz_j\) 为 \(p\) 处单位。对更大奇素数用相邻两个分子互无公共奇素因子。对 2 用 \(j=2^{s-1},2^s-1\)，两者 \(M/b_j\) 均为奇数，两分子最大公因数的二进赋值恰为 \(v_2(g)\)。

## 使系数非负

任取目标 \(y\in (g/M)\mathbb Z,\ y\asymp s4^{-s}\)。从某个整数表示出发，对 \(j=d,\ldots,J+1\) 依次处理。由于
\[
 \frac{z_{j-1}}{z_j}
 =\frac{2(2j+1)(1+s(2j-1))}{(j-1)(1+s(2j+1))},
\]
可将第 \(j\) 项系数按右端分子取最小非负剩余，差额用第 \(j-1\) 项补上。于是 \(0\le u_j\ll sj^2\)。又 \(z_j\asymp s4^{-j}/\sqrt j\)，故
\[
 \sum_{j>J}u_jz_j\ll s^2J^{3/2}4^{-J}=o(s4^{-s}).
\]
所以剩下的 \(u_J\) 为正，且 \(u_J\ll\sqrt J\,4^{J-s}\ll J^{10}\)。

由 Binet 矩或直接积分知 \(Y\sim(1+3s)/(12m^2)\)，且 \(g/M=o(Y)\)，故最近格点可作为 \(y\)。最后估计原点的导数。由 \(C_j'(0)=2((j-1)!)^2/(2j)!=O(4^{-j}j^{-3/2})\)，得 \(Q'(0)\ll y/(sJ)=o(m^{-2})\)。而 \((m^2+t)Q'(t)\) 严格递增并趋向无穷，故余项恰有一个正零点。

因此 \(\gamma\) 有理当且仅当所有充分大的 \(s\) 均存在满足以上限制且带符号积分误差恰为零的 \(Q\)。反方向只需有一次精确等式。这个结论允许强烈抵消，即使系数非负、余项只有一次变号。

[构造核验](verify_gamma_pollaczek_one_change.py)用[贝塞尔整数算法](verify_gamma_million_bessel.py)计算 \(\lfloor 2^{25000}\gamma\rfloor\)，上下端点取整一致，再用 Arb 独立复核。随后用逐级最大公因数计算非负系数，逐项核对整数等式及原点导数上界。\(s=8,\ldots,13\) 全部通过，最高次数 8191。选格点时使用了由贝塞尔公式求出的有限位信息。
