# 用整递推放大步长

取[相邻窗口](gamma_mellin_window_zh.md)的同一假设
\[
 \max_{j\in I_N}\|m S_j\|\le k^3E_N,\qquad m\in\mathbb Z_{>0}.
\]
存在常数 \(\beta>0\)，当 \(N\) 充分大时，要么 \(m\ll_\delta k^3\)，要么 \(m>\exp(N^\beta)\)。以下给出推导。这里窗口比 \(\delta\) 固定，若允许 \(\delta\) 变化，文中的 \(\beta\) 可依赖 \(\delta\)。

## 短多项式

对充分大整数 \(D\)，有非常数整数多项式 \(P\) 次数不超过 \(D\)，系数在 \(\{0,\pm1\}\) 中，常数项为 1，且在 1 处的阶数至少为
\[
 l=\lfloor c_0\sqrt{D/\log D}\rfloor .
\]
对所有零一系数多项式，按在 1 处的前 \(l\) 个 Taylor 系数分类。类数至多 \(\prod_{j<l}(2(D+1)^{j+1})\)，取充分小的 \(c_0>0\) 即小于 \(2^{D+1}\)。作差后去掉零端的单项式因子并调整符号即可。

设 \(Q=P^2,\ q=\deg Q\le 2D\)，\(E\) 表示向右移位，\(y_j\) 是距 \(mS_j\) 最近的整数。若
\[
 Q(E^a)y_j=0\qquad(1\le a\le q+1)
\]
对所有窗口能容纳的起点都成立，且 \(q(q+1)<k\)，则对每个 \(a\ge1\) 及相应起点同样成立。事实上令 \(e_i\) 为初等对称多项式，由特征多项式 \(\prod_{h=0}^q(T-X^h)\) 得
\[
 Q(X^a)=\sum_{i=1}^{q+1}(-1)^{i-1}e_i(1,X,\ldots,X^q)Q(X^{a-i})
 \quad (a>q+1).
\]
每项涉及的最大移位至多 \(iq+(a-i)q=aq\)，故可归纳。

## 小步长强制整数等式

假设 \(\log^6 N\le D\le N^{1/10}\)。在[割线公式](gamma_mellin_saddle_zh.md)上，\(Q(E^a)\) 乘上 \(Q((1+e^{-y})^{-a})\)。在 \(y\ge(\log N)/2\) 时，以 \(x=(1+e^{-y})^{-a}\) 有
\[
 |P(x)|\le(D+1)D^l(1-x)^l\le(D+1)(Da/\sqrt N)^l
\]
由实 Taylor 余项得出。在其余部分 \((1+e^{-y})^{-N}\le e^{-c\sqrt N}\)，且多项式的系数和至多 \((D+1)^2\)。外弧误差同样可忽略。故对 \(a\le q+1\)
\[
 |Q(E^a) S_j|\le \exp(-c_1\sqrt{D/\log D}\log N)
\]
其中 \(c_1>0\) 绝对。若 \(\log m\le(c_1/2)\sqrt{D/\log D}\log N\)，则 \(Q(E^a)y_j\) 绝对值小于 1，因为取整产生至多 \((D+1)^2 k^3 E_N\) 的误差。故可以放大步长。
## 大步长的下界

取 \(a=\lfloor\delta N/(4D)\rfloor\)。令 \(x(y)=(1+e^{-y})^{-1}\)，
\(g(y)=-\Im(V(y+i\pi)-L)/\pi\)，这里 \(L=\gamma\) 是极限。由割线展开，\(e^{y^2}g(y)\) 是非零常数乘以 \(\sin(2\pi y)\) 加 \(O(y^{-2})\)，误差的一阶导数亦为 \(O(y^{-2})\)，后者由 \(E_1\) 积分或复邻域 Cauchy 估计得到。故对充分大 \(Y\)，在 \([Y,3\log N]\) 内它仅有 \(O(\log N)\) 个简单零点 \(y_i\)，各自邻近半整数。用
\[
 R(X)=\pm\prod_i(X-x(y_i))
\]
配号，使 \(R(x(y))g(y)\ge0\) 在这段上成立。系数和至多 \(\exp(O(\log N))\)。于是 \(R(E)Q(E^a)y_N=0\) 仍成立，全部移位均在窗口内。
置 \(\tau=\sqrt{\log D/D}\)，取以 \(y_*=\log(N/\sqrt{D\log D})\) 为中心的长度 4 的区间。其中有一个固定正长度的子段，离所有零点的距离至少为固定正常数。在该段
\[
 x(y)^N\ge e^{-C\sqrt{D\log D}},\qquad
 |R(x(y))g(y)|\ge e^{-C\log^2N}.
\]
后一式使用 \(x'(y)\gg N^{-3}\) 在相关区间成立。变量 \(u=x(y)^a\) 在子段上扫过长度 \(\asymp_\delta\tau\) 的区间 \(J\)，其上 \(1-u\asymp_\delta\tau\)，且 \(du/dy\asymp_\delta\tau\)。

我们有 \(\max_J|P|\ge\exp(-C_\delta\log(D+1)/\tau)\)。给出初等证明。在单位圆内 \(|P|\le M=D+1\)。若在 \(J\) 上 \(|P|\le M e^{-H}\)，以 \(J\) 为直径的上半圆盘中，\(\log(|P|/M)\) 在直径上至多为 \(-H\)，圆弧上至多为零。平移缩放至单位上半圆盘，以调和函数
\[
 -H\,\Re(1-z^2+2iz)
\]
作上界。它在直径上至少为 \(-H\)，在半圆弧上非负。故在 \(J\) 中点附近半径为其长度的 \(1/20\) 的圆盘上，模至多 \(M e^{-H/2}\)，下半部由共轭得到。以原点为中心通过 \(J\) 中点的圆上，有长度 \(\gg_\delta\tau\) 的弧享有此界。由 \(P(0)=1\) 的 Jensen 不等式，\(H\ll_\delta(\log M)/\tau\)。再用 \(|P'|\le D(D+1)\) 将最大值推广到一小段，得到
\[
 \int_J P(u)^2\,du\ge \exp(-C_\delta\sqrt{D\log D}).
\]

于是同号部分积分至少为 \(\exp(-C_\delta\sqrt{D\log D})\)，这里 \(\log^2N=o(\sqrt{D\log D})\)。对 \(y>3\log N\) 使用 \(|P(x(y)^a)|\le (D+1)(Da e^{-y})^l\)，此段和外弧在 \(\log D/\log N\) 足够小时均比上述下界小一半以上。因此放大步长后
\[
 |R(E)Q(E^a)S_N|\ge \exp(-C'_\delta\sqrt{D\log D}).
\]
最近整数条件给出乘以 \(m\) 后的绝对值至多 \(\exp(O(\log N))k^3 E_N=o(1)\)。

## 覆盖

综上，每个 \(\log^6N\le D\le N^{\beta_0}\) 排除
\[
 C'_\delta\sqrt{D\log D}\le\log m
 \le(c_1/2)\sqrt{D/\log D}\log N.
\]
取固定充分小的 \(\beta_0>0\)，右端至少是左端的两倍。相邻整数 \(D\) 的区间重叠。下端起点 \(O_\delta(\log^3 N\sqrt{\log\log N})\) 由[不同步长差分](gamma_mellin_window_product_zh.md)覆盖，顶端超过 \(N^{\beta_0/2}\)。取 \(\beta=\beta_0/2\) 即得结论。


