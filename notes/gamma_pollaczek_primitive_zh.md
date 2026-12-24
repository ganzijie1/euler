# 整数值原函数对 Binet 绝对误差的限制

取实多项式 \(Q(t)\)，满足 \(Q(-j^2)\in\mathbb Z\) 对所有整数 \(j\) 成立。设 \(\deg Q\le Cm,\ b\ge1,\ \log b=o(m)\)，其中 \(C\) 固定。置
\[
 P(t)=b-(m^2+t)Q'(t),\qquad
 E=\int_0^\infty |P(t)|\frac{w(t)}{m^2+t}\,dt .
\]
则 \(\log E\ge-o(m)\)。因此，即使允许 \(Q\) 的系数任意大，此类构造只要余项保持同一符号，就无法达到[曲线周期方法所用的指数精度](gamma_pollaczek_small_values_zh.md)。

## 分母收益

记 \(\mathcal L(f)=\int_0^\infty f(t)w(t)\,dt\)。由 Bernoulli 矩，
\[
 \mathcal L(Q')=-\tfrac12\mathcal B(Q(-X^2)-Q(0)),\quad
 \mathcal B(X^j)=B_j .
\]
整数值多项式有整数 Newton 系数，且 \(\mathcal B(\binom Xj)=(-1)^j/(j+1)\)，由 \(\log(1+z)/z\) 的生成函数即得。故 \(2\operatorname{lcm}(1,\ldots,2\deg Q+1)\) 足以清分母。

## 从实轴控制负轴

对任意正整数 \(k=o(m)\)，有
\[
 \sup_{0\le x\le k}|P(-x^2)|
 \le E\exp(O_C(\log m+k\log(m/k))).
\]
为证此式，用[正交多项式](gamma_pollaczek_optimal_zh.md) \(q_j(9t)\)，其中 \(j\) 遍历不超过 \(2\deg P+1\) 的正奇数。相对于 \(9u(9t)\,dt\)，其平方范数为 \(1/(4j)\)。由同篇的 Cauchy 估计，正轴上有
\[
 |q_j(9t)|\ll \log(2j)e^{3\pi\sqrt t}.
\]
因 \(u(9t)e^{3\pi\sqrt t}/w(t)\ll e^{-\pi\sqrt t}\)，每个正交展开系数均为 \(O_C(m^4 E)\)。负轴上用
\[
 q_j(-9x^2)=\frac2j[z^{j-1}]\frac{((1+z)/(1-z))^{6x}}{1-z^2}
\]
并取半径 \(1-k/m\)，即得所需估计。

## 整数差分

若某子列 \(E\le e^{-\delta m}\) 且 \(\delta>0\)，取
\(k=\lceil\sqrt{m(1+\log b)}\rceil=o(m)\)。沿负轴积分得，对 \(|j|\le k\)，
\[
 Q(-j^2)-Q(0)=b\log(1-j^2/m^2)+O(e^{-\delta m+o(m)}).
\]
取节点 \(-k,\ldots,k\) 上的 \(2k\) 阶差分，左端为整数，误差只放大 \(4^k=e^{o(m)}\) 倍。右端主项严格为负，其绝对值 \(A\) 满足
\[
 \frac{b(2k-1)!}{(m+k)^{2k}}\le A\le
 \frac{2b(2k-1)!}{(m-k)^{2k}} .
\]
直接将 \(\log(1-x^2/m^2)\) 拆为两个对数并对 \(2k\) 阶导数作单位立方体积分即可。由 Stirling 公式，\(A\to0\) 且 \(\log A=-o(m)\)。因此该整数严格处于 \((-1,0)\)，矛盾。

这里限制的是绝对误差。允许正负抵消时，仍需独立估计带符号积分。
