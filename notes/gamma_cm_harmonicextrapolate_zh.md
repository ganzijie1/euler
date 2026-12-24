# 共同值的实数外推与最小下标

设整数多项式 \(P=\sum_{i=m}^N w_i x^i\) 满足 \(w_m\ne0,\ 1\le m\le N\)，对数和为零，总质量 B，调和数和 T。令 \(E=\|P\|\le N^A\)，A 为固定正数。若区间 \([Q,2Q]\) 内有 n 个不同素数满足 \(V_q(P)=Y\)，且 \(n/\log N\to\infty\)，则
\[
 m\gg_A n/\log N,\qquad
 |Y-B\gamma|\le E(C_A\log N/Q)^n .
\]
不要求端点导数消失。

## 用零点控制高阶系数

写
\[
 f(u)=\int_0^\infty P(e^{-t})u K(ut)dt,\quad
 K(z)=1/z-1/(e^z-1),\quad
 H(u)=f(1)-2f(u)+f(u^2)-(1-u)^2(T-Y).
\]
则 \(f(1)=T-B\gamma\)，由[去极点公式](gamma_cm_harmonicstrip_zh.md)，H 在 \(u=1/q\) 有 n 个零点，且 \(H(0)=Y-B\gamma\)。

在 \([0,1]\) 的实点 u 周围取半径 \(1/(10(1+t))\) 的复圆盘，两个函数 \(K(ut),K(u^2t)\) 在其上均一致有界，因为虚部参数绝对值小于 1 且实部下界为 \(-1\)，零点处可去。由 Cauchy 估计，对 \(n\ge3\)
\[
 \max_{0\le u\le1}|H^{(n)}(u)|/n!
 \ll C^n\int_0^\infty(1+t)^n|P(e^{-t})|dt
 \le E[C_1(\log N+n/m)]^n.
\]
最后一步在 \(t\le C_2\log N\) 用 \(K(t)\gg1/(1+t)\)，吸收多出的 \(\log N\) 因子。其余部分用
\[
 |w_i|\ll E N^2(2N^2)^i,\qquad |P(e^{-t})|\ll E e^{-mt/2}
 \quad(t\ge C_2\log N),
\]
由 Markov 导数界和几何级数即得。

记 \(D=\log N+n/m\)。对 \(0\le j<n\) 用 Rolle 定理在 \([0,1/Q]\) 取得 \(H^{(j)}\) 的 \(n-j\) 个零点，然后用插值余项，得
\[
 |H^{(j)}(0)|/j!\le E(C_3 D/Q)^n Q^j .
\]
## 最小下标的抽取

若 \(m\le c n/\log N\) 且 c 足够小，则 \(D\le2n/m\)。取 \(n/4\le j\le n/2,\ j\equiv2\bmod4\)。由 Bernoulli 展开，\(f(u^2)\) 在该阶的系数为零，而
\[
 \left|\frac{H^{(j)}(0)}{j!}\right|
 =\frac{2|B_j|}{j}\left|\sum_i w_i i^{-j}\right|,
 \qquad \frac{|B_j|}{j}=\frac{2(j-1)!}{(2\pi)^j}\zeta(j)
\]
这里 \(B_j\) 是 Bernoulli 数。由前面的导数界，
\[
 \left|\sum_i w_i (m/i)^j\right|
 \le E C_4^n (n/(Qm))^{n-j}.
\]
由区间素数个数上界，\(n/Q\to0\)，故右边比任意固定的 \(e^{-C_5n}\) 更小。

为消去紧跟 m 的项，取
\[
 R(x)=\prod_{i=m+1}^{2m}\frac{x-(m/i)^4}{1-(m/i)^4}.
\]
其系数绝对值和至多 \(2^m(2m)^m/m!\le(4e)^m\)。取最小的合适 j，将上述矩按 R 系数组合，涉及的最高阶 \(j+4m\le n/2\)。于是
\[
 \sum_{i=m}^N w_i(m/i)^j R((m/i)^4)=o(1).
\]
第一个贡献为整数 \(w_m\)，到 \(2m\) 为止的其余项为零。

对余下尾部，不能直接把每个系数的 Markov 上界相加。设 \(P_>=P-\sum_{i\le 2m}w_ix^i\)，对各阶 \(b=j+4l\) 用
\[
 \sum_{i>2m} w_i(m/i)^b=
 \frac{m^b}{(b-1)!}\int_0^\infty t^{b-1}P_>(e^{-t})\,dt.
\]
取 \(t_0=C_6\log N\)，\(C_6\) 足够大。前段用 \(\sup|P_>|\le E\exp(O(m\log N))\)，得
\(E\exp(O(m\log N))(e m t_0/b)^b\)。后段由系数界直接求几何级数，
\(|P_>(e^{-t})|\ll E e^{-3mt/2}\)，故贡献 \(O(E(2/3)^b)\)。取 c 充分小，两项即使乘 \((4e)^m\) 仍趋零。因此 \(w_m=o(1)\)，与非零整数矛盾。所得最小下标下界代回 \(j=0\) 的插值估计即证。

## 偶次结构使误差指数接近翻倍

实际上在相同条件下
\[
 |Y-B\gamma|\le E(C_A\log N/Q)^{2n-2}.
\]
因为 \(K(-v)=1-K(v)\)，H 减去其一次项 \(c u\) 后为偶函数 \(g(u)\)。置 \(G(x)=g(\sqrt x)\)。它在零点右侧光滑，由偶函数的有限 Taylor 展开可见。对 \(j=n-1,n\)，
\[
 \sup_{0\le x\le Q^{-2}}|G^{(j)}(x)|/j!
 \le \sup_{|u|\le Q^{-1}}|g^{(2j)}(u)|/(2j)!
 \le E(C_A\log N)^{2j}.
\]
第一个不等式可在 j+1 个不同正点插值，次数 j 的插值多项式复合 \(x=u^2\) 后在正负两侧与 g 各有 j+1 个交点，对差用 Rolle 定理再令节点并合。第二个不等式复用前文的导数与最小下标估计，负轴由偶性处理。

令 \(x_i=q_i^{-2}\)，则 \(G(x_i)=-c\sqrt{x_i}\)。取这 n 个点的 \(n-1\) 阶差商，因
\[
 |[x_1,\ldots,x_n]\sqrt x|
 \ge |\tbinom{1/2}{n-1}| Q^{2n-3},
\]
故 \(|c|\le E(C_A\log N)^{2n-2}Q^{3-2n}\)，其中指数型常数已吸收二项式因子的倒数。

对 G 在 n 个点外推到零。插值误差至多 \(E(C_A\log N/Q)^{2n}\)。而 \(\sqrt x\) 的同一套插值在零点的值落在 \([0,1/Q]\)。事实上用
\[
 \sqrt x=\frac1\pi\int_0^\infty \frac{x}{x+t}\frac{dt}{\sqrt t},
\]
被积有理函数 \(x/(x+t)\) 的插值在零点为 \(\prod_i x_i/(x_i+t)\)，由通分后比较在 \(-t\) 处的值即得。乘积不超过任意一个因子，故积分上界成立。合并即证。

若 \(Q\to\infty,\ \log\log N=o(\log Q)\)，并且该区间的所有素数都有共同值，满足上述假设，则相对 E 的误差至多 \(\exp(-(2+o(1))Q)\)，这里用素数定理 \(n\sim Q/\log Q\)。

