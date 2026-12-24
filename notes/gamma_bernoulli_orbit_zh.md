# 单个素数幂上的平移与反射

沿用[两个尺度的 Bernoulli 和](gamma_bernoulli_window_zh.md)中的整数 \(J_d(z)\) 和 \(D_d=4\operatorname{lcm}(1,\ldots,d)\)。设 \(N\) 充分大，\(M=\lfloor1.9N\rfloor,\ H=\lfloor e^{0.12N}\rfloor\)。

## 平移覆盖

在 \(N<d=p^k\le M\) 中存在一项，使每个 \(r\bmod p\) 都有
\[
 H^{-1}\#\{1\le z\le H:J_d(z)\equiv r\bmod p\}
 =1/p+O(e^{-0.03N}).
\]

先证明至少一个这样的 \(d\) 满足
\[
 \|qD_{d-1}\log2\|> e^{-0.06N}\qquad (1\le q\le e^{0.03N}).
\]
否则，对每个这样的 \(d\) 都能找到整数 \(a_d,q_d\) 满足相反不等式，即
\(|q_d D_{d-1}\log2-a_d|\le e^{-0.06N}\)。
若相邻两项为 \(d=p^k<d'\)，则 \(D_{d'-1}=pD_{d-1}\)，故
\[
 |p a_d q_{d'}-a_{d'}q_d|\le(p+1)e^{-0.03N}<1.
\]
这些分数 \(a_d/(q_dD_{d-1})\) 全相等。用第一项的分母、最后一项的误差，并注意最后的 \(D_{d-1}\ge D_M/M\)，得到
\[
 |q_{\rm first}D_N\log2-a_{\rm first}|
 \le e^{(-0.93+o(1))N}.
\]
这与前文 Laurent 积分证明的下界矛盾。

固定这样的 \(d\)，令 \(\beta=D_{d-1}\log2,\ \theta=D_{d-1}\gamma\)。由 Dirichlet 抽屉原理，有既约 \(a/q\) 使
\[
 e^{0.03N}<q\le\lceil e^{0.06N}\rceil,\qquad
 |\beta-a/q|\le e^{-0.06N}/q .
\]
每连续 \(q\) 个点 \(\theta+z\beta\bmod1\) 都能逐点配到一组旋转后的等距网格，距离至多 \(e^{-0.06N}\)。因此任意圆弧的频率误差为 \(O(1/q+e^{-0.06N}+q/H)=O(e^{-0.03N})\)。负方向同样成立。

由前文 Euler–Maclaurin 估计与 \(p\mid I_d(z)\)，\(J_d(z)\bmod p\) 等于 \(p(\theta+z\beta)\) 略作扰动后取最近整数再模 \(p\)。扰动在 \(|z|\le H\) 上至多 \(e^{-0.10N}\)。各剩余类对应长度 \(1/p\) 的圆弧，边界扩张或收缩均在上述误差内。

## 检查原点是否为反射中心

在选出的同一个 \(d\) 上，
\[
 \frac1H\#\{1\le z\le H:J_d(z)+J_d(-z)\not\equiv0\bmod p\}
 =\min(1,p\|2\theta\|)+O(e^{-0.029N}).
\]
理由是两个相反位移的和为 \(2\theta\)。未扰动时，取整后互为相反数等价于点与其平移 \(2\theta\) 后落在同一条长度 \(1/p\) 的网格圆弧。满足条件的总长度是 \(\max(0,1-p\|2\theta\|)\)。至多 \(O(p)\) 条圆弧的误差相加，直接估计给出 \(O(p e^{-0.03N})\)，因此此处保守取 \(O(e^{-0.029N})\)。

若 \(\gamma\) 有理，反射失败的比例最终至多 \(O(e^{-0.029N})\)，尽管各剩余类的频率几乎相同。还缺一个强制反射失败的下界。

## 对每个素数幂都有效的版本

只改动斜率。令 \(v=\lfloor d/2\rfloor\)，
\[
 T_d=D_d\sum_{j=1}^{v}\frac{B_{2j}}{2j}
 ((2v)^{-2j}-v^{-2j}),\qquad
 W_d(z)=\left\lfloor A_d(0)/4^{hs}+zT_d+1/2\right\rfloor .
\]
这里不要求 \(T_d\) 是二进分数。两尺度 \(2v,v\) 的主项 \(D_d(f_{2v}-f_v)\) 是 \(p\) 的倍数，故
\[
 \operatorname{dist}(T_d-D_d\log2,p\mathbb Z)
 \le e^{-(\log\pi+o(1))d}.
\]
这是用首个省略阶 \(2v+2=d+O(1)\) 得到的。尤其对 \(|z|\le H_d=\lfloor e^d\rfloor\)，总的取整前扰动至多 \(e^{-0.13d}\)。

对每个充分大的 \(d=p^k\)，若 \(1\le q\le e^{0.03d}\)，有
\[
 \|q D_{d-1}\log2\|> e^{-0.90d}.
\]
事实上在[区间证明](gamma_bernoulli_window_zh.md)的积分论证中改用 \(D_{d-1}\)，仍有 \(6(\lfloor0.11d\rfloor+1)<d-1\)，两个趋零界均成立。依次取抽屉数 \(\lceil e^{0.90d}\rceil\) 和样本量 \(H_d\)，上文的圆弧频率估计逐字适用。设
\[
 R_d=\frac1{H_d}\#\{1\le z\le H_d:
 W_d(z)+W_d(-z)\not\equiv0\bmod p\}.
\]
则
\[
 R_d=\min(1,p\|2D_{d-1}\gamma\|)+O(e^{-0.029d}),\qquad
 \limsup_{d=p^k\to\infty}R_d=
 \begin{cases}
 0&\gamma\in\mathbb Q,\\
 1&\gamma\notin\mathbb Q .
 \end{cases}
\]

证明最后的二分结论。若上极限小于 1，则存在固定 \(\varepsilon>0\) 使对所有充分大素数幂都有 \(p x_{d-1}\le1-\varepsilon\)，其中 \(x_j=\|2D_j\gamma\|\)。由
\(x_d=\min(p x_{d-1},1-p x_{d-1})\)，一旦 \(x_d\ge\varepsilon\)，以后永远有此下界，与后续出现任意大素数矛盾。故最终总取第一项，\(x_d\) 每逢素数幂至少翻倍，只能最终为零。反向对有理数直接成立。

## 为什么平移覆盖尚未给出无理性

把 \(W_d(z)\) 里的截距 \(A_d(0)/4^{hs}\) 换成 0 就得到一个对照。斜率完全相同，每种余数仍近乎等频，取整后却几乎总是关于零点反对称。这里丢掉了原截距与斜率共用的 Bernoulli 数。要利用这种共用关系，还需证明原截距让反射失败比例无穷多次超过某个正常数。

[精确计数](check_gamma_bernoulli_orbit.py)利用两项下取整之和只取相邻两个整数的性质。置 \(U=A_d(0)/4^{hs}+1/2\)，\(j=\lfloor2U\rfloor\)。两项之和为 \(j\) 或 \(j-1\)，后者出现 \(H_dj-\sum_{z=1}^{H_d}(W_d(z)+W_d(-z))\) 次。两组下取整和可用欧几里得算法求出。在 \(8\le d=p^k\le512\) 的 112 个参数中，有 99 个满足 \(R_d=1\)。在 \(d\le13\) 另用逐项枚举核对结果。
