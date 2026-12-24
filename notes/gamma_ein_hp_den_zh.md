# Hessami Pilehrood 逼近约分后的分母

记 \(p_n,q_n\) 为[高阶消失积分](gamma_ein_integral_high_zh.md)中的有理数和整数，定义 \(b_n\) 为 \(p_n/q_n\) 约分后的正分母。使用[原文 (21)、(22)](https://arxiv.org/pdf/1010.1420#page=8)和[推论 1](https://arxiv.org/pdf/1010.1420#page=12)。下面的分母分析属于研究推导。

## 单个下标的算术

对 \(P\in\mathbb Z[t]\)，积分坐标满足
\[
 A(P)-2H_nB(P)\in\mathbb Z .
\]
因为 \(w_j=j!\binom nj^2\) 同时被 \(j!\) 和 \(n(n-1)\cdots(n-j+1)\) 整除，所以 \(w_j H_j\) 和 \(w_j(H_n-H_{n-j})\) 都是整数。特别地
\[
 k_n=2H_n q_n-p_n\in\mathbb Z,\qquad
 \frac{p_n}{q_n}=2H_n-\frac{k_n}{q_n}.
\]
置 \(D_n=\operatorname{den}(2H_n)\)，则
\[
 \operatorname{den}(p_n)=D_n/\gcd(D_n,q_n)\mid b_n.
\]
同时，在整系数且导数被 \((n!)^2\) 整除的积分中，\(A,B\) 都是整数，故 \(D_n\mid B\)。

对素数 \(p\) 写 \(n=ap+s,\ 0\le s<p\)，有
\[
 q_n\equiv q_s,\qquad k_n\equiv k_s-a(a+2)q_s\pmod p.
\]
第一式由 \(j\ge p\) 的项含 \(j!\) 可得。第二式使用
\[
 k_n=\sum_{j=0}^n\left(2\binom nj
 \left.\frac{d}{dt}(t)_j\right|_{t=n}
 +\binom nj^2 j!H_j\right).
\]
对 \(j<p\) 的部分取模即 \(k_s\)。对 \(j\ge 2p\)，下降阶乘每项导数都至少剩一个 \(p\) 因子，且 \(j!H_j\) 亦被 \(p\) 整除。后一点由 \(v_p(j!)>\lfloor\log_p j\rfloor\) 得到。对 \(j=p+i,\ 0\le i<p\)，依次使用
\[
 \binom n{p+i}\equiv a\binom si,\qquad (t)_{p+i}\equiv(t^p-t)(t)_i,\qquad (p+i)!H_{p+i}\equiv-i!\pmod p .
\]
代入即得公式。特别地，素数 \(p\) 同时整除 \(q_n,k_n\) 的条件只取决于 \(n\bmod p\)。

## 几乎所有下标

对任意 \(\varepsilon>0\)，当 \(N\) 充分大时，
\[
 \#\{N\le n\le2N:\log b_n<(1-\varepsilon)n\}
 =O_\varepsilon(N^{2/3}).
\]
先证 \(\log D_n=n+o(n)\)。上界由最小公倍数和素数定理。下界固定 \(0<\eta<1\)，取 \(\eta n<p\le n\) 的奇素数。对充分大的 \(n\)，\(pH_n\equiv H_{\lfloor n/p\rfloor}\not\equiv0\bmod p\)，因为右端仅有有限种非零有理数。故这些素数均整除 \(D_n\)，再令 \(\eta\) 趋零。

下面估计 \(Z(p)=\#\{0\le i<p:q_i\equiv0\bmod p\}\)。相邻项不能同为零，这从递推和 \(q_0=1\) 得到。若 \(q_i\equiv q_{i+h}\equiv0\)，其中 \(1\le h<p,\ i+h<p\)，则 \(R_h(i)\equiv0\)，其中
\[
 R_0=0,\quad R_1=1,\quad R_{j+1}(X)=2(X+j+1)R_j(X)-(X+j)^2R_{j-1}(X).
\]
此处由 \(q_{i+h}\equiv R_h(i)q_{i+1}\) 得到。\(R_h\) 的次数为 \(h-1\)，首项系数为 \(h\)，故每个间距 \(h<p\) 至多有 \(h-1\) 个起点。把有序零点间隔分为至多 \(K\) 和大于 \(K\) 的两类，得
\(Z(p)\le1+K^2+p/K=O(p^{2/3})\)，取 \(K=\lfloor p^{1/3}\rfloor\)。

对区间 \(N\le n\le2N\)，固定小的 \(\eta>0\)，将 \(\eta N<p\le n\) 中还整除 \(q_n\) 的素数对数求和。再对 \(n\) 求和，因 \(q_n\equiv q_{n\bmod p}\)，总和至多
\[
 \sum_{\eta N<p\le2N}(N/p+2) Z(p)\log p=O_\eta(N^{5/3}).
\]
故只有 \(O_{\eta,\varepsilon}(N^{2/3})\) 个下标损失超过 \(\varepsilon N/3\)。选 \(\eta<\varepsilon/3\) 再用素数定理即可。

最后若 \(p_n/q_n=a_n/b_n\) 已约分，论文的误差渐近式给出
\[
 \log|b_n\gamma-a_n|=\log b_n-4\sqrt n+O(1).
\]
所以即使充分约分，对上述绝大多数下标残差仍指数增长。尚不能排除稀疏的例外子列。

## 将例外数改进到对数级

实际上对上面的同一条件，例外数至多为 \(O_\varepsilon(\log N)\)。这里直接利用两个不同下标的公共素因子。

设 \(S_n=\{p:\ \eta N<p\le n,\ p\mid q_n\}\)，用 \(\mu(S)=\sum_{p\in S}\log p\) 衡量大小。上节表明取足够小的 \(\eta>0\) 后，每个例外满足 \(\mu(S_n)\ge\delta N\)，其中 \(\delta>0\) 只依赖于 \(\varepsilon\)。若 \(m=n+h\le2N,\ h\ge1\)，前述递推在整数下标上仍给出
\[
 \mu(S_n\cap S_m)\le \log R_h(n)\le h\log(4N).
\]
事实上 \(q_n,q_{n+1}\) 互素，由[高阶积分](gamma_ein_integral_high_zh.md)的递推论证可知。故公共素数都整除 \(R_h(n)\)，无需 \(m<p\)。为保证整数 \(R_h(n)\) 非零，记 \(r_j=R_j(n)\)。由 \(r_1=1,r_2=2(n+2)\)，归纳得
\[
 n+j+1\le r_{j+1}/r_j\le2(n+j+1)
 \quad (1\le j<h).
\]
下界用 \(r_j/r_{j-1}\ge n+j\) 代回递推即可。

把 \([N,2N]\) 分成长度至多 \(\delta^2N/(6\log(4N))\) 的小区间。在任一个区间中若有 \(M\) 个例外，取这些集合示性函数之和并在素数上用加权 Cauchy 不等式。素数定理给出全集测度至多 \(3N\)，故
\[
 (M\delta N)^2\le3N(3MN+M^2\delta^2N/6).
\]
于是 \(M\le18/\delta^2\)。区间只有 \(O_\varepsilon(\log N)\) 个，故结论成立。若只考虑 \(\log b_n=o(n)\) 的下标，其素数集合在 \((N/4,N]\) 内除去的权重是 \(o(N)\)，因而任意两者的距离至少为 \((3/4-o(1))N/\log(4N)\)。
