# 正整数对数积分的对数次数上界

以下为待独立复核的推导。设 \(A,B\) 是整数且 \(\delta=A-B\gamma>0\)。存在
\[
 G(t)=\sum_{j=0}^{N}(u_j\log t+v_j)t^j/j!>0\quad(t>0),
 \quad u_j,v_j\in\mathbb Z,\quad
 \sum u_j=B,\quad\sum(u_jH_j+v_j)=A
\]
满足
\[
 N=O(1+\log(1+|B|)+\log^+(1/\delta)).
\]
正性在这里要求严格不等式 \(\delta>0\) 作为输入。

## 预留正量

取充分大素数 \(p\)，令 \(a=\lfloor p/10\rfloor,\ b=a+p-1,\ m=\lfloor0.6p\rfloor\)，取 \(K\) 为不超过 \(10^{-5}p\) 的最大偶数，\(L=\lfloor0.002p\rfloor\)。要求 \(\delta\ge e^{-10^{-5}p}\) 且 \(|B|\le e^{0.0001p}\)。由 Bertrand 定理可以取 \(p\) 为上述次数上界的量级或更小。

沿用[指数取整](gamma_period_log_explift_zh.md)的 \(e_j\leftrightarrow z^j,\ y=1-z\)。令
\[
 S(z)=p^{-1}\sum_{j=a}^{b}z^j,\qquad W(t)=p^{-1}\sum_{j=a}^b e_j(t).
\]
\(S\) 模 \(y^K\) 的系数全为整数，因为 \((1-z^p)/(p(1-z))\) 的前 \(p-1\) 项如此。取 \(d=m-K\)，令
\[
 U_0=Bz^d [z^{-d}S]_{<K},
\]
方括号表示在 \(y=0\) 截断。因此 \(U_0\) 有整数系数，模 \(y^K\) 等于 \(BS\)，次数至多 \(m\)。展开各项 \((1-y)^{j-d}\) 可得系数绝对值和至多 \(|B| K 2^K\binom{2p}K\)。

对 \(U_0\) 按前文逐素数修正。那里只用到初始项模 \(y^K\) 的 \(\mathcal H U_0+U_0\log z\) 分母整除 \(\operatorname{lcm}(1,\ldots,m)\)，此处亦然。得到整数 \(U=\sum u_j z^j\)，其支撑落在 \([0.29p,0.61p]\)，且
\[
 \sum|u_j|\le |B| K 2^K\binom{2p}K+
 m 2^K\binom{m+K}K4^{K+o(K)}\le e^{0.0004p}.
\]
同时 \(U\equiv BS\) 且 \(\mathcal H U+U\log z\) 的前 \(K\) 项为整数。

## 控制投影的逐点误差

用[实投影](gamma_period_log_lift_zh.md)中的 \(R_j\)，这次每个 \(j\) 都取投影次数 \(L\)。记
\[
 Q_0=\delta W-\sum u_j e_j R_j,\qquad
 E_j=e^{-t}e_j(t)(\log t-R_j(t)).
\]
则 \(Q_0\) 对应的多项式模 \(y^K\) 等于 \(AS-\mathcal H U-U\log z\)，前 \(K\) 项为整数。其幂基支撑在 \([a,b]\)。

利用投影的平方误差估计，
\[
 \|E_j\|_1\le \binom{j+L}L^{-1/2}\le e^{-0.0049p}
\]
对充分大 \(p\) 成立，最后使用 \(\binom{j+L}L\ge(j/L)^L\)。而 \(e_j R_j\) 对应于 \(z^j(H_j-\gamma-\sum_{k=1}^L y^k/k)\)，所以其系数绝对值和至多 \(e^{0.0015p}\)（留有指数余量）。每个 \(e^{-t}e_i\) 的值和导数绝对值至多一，后者由相邻项相减得到。在 \([a-1,b+1]\) 上对数项及其导数仅增加多项式因子，于是 \(|E_j'|\le e^{0.0015p}\)。用长度 \(e^{-0.0032p}\) 的区间求平均，得 \([a,b]\) 上 \(|E_j|\le 2e^{-0.0017p}\)。而同区间内 \(e^{-t}W(t)\gg p^{-3/2}\)，取 \(i=\lfloor t\rfloor\) 用 Stirling 公式即可。

在 \(t<a\) 或 \(t>b\)，对所有 \(0.29p\le i\le0.62p\)，分别用 \(e_a,e_b\) 比较。前者有
\[
 e_i/e_a\le (t/a)^{i-a}2^{-(i-\lceil 2a\rceil)},
\]
后者有
\[
 e_i/e_b\le (b/t)^{b-i}(0.8)^{\lfloor0.8b\rfloor-i}.
\]
故即使乘 \(1+|\log t|\)，比值也至多 \(e^{-0.04p}\)，因为附带幂次吸收了无界的对数。结合系数界，全部区间都有
\[
 \left|\sum u_j e_j(\log t-R_j)\right|\le e^{-0.001p}W(t).
\]

## 朝同一方向取整

\(Q_0\) 对应的幂多项式模 \(y^K\) 有整数系数。先取一个支撑在 \([a,a+K-1]\) 的整数多项式与它同余，只需除以 \(z^a\) 再截断乘回。差是实系数的 \(z^a y^K\) 倍数。故可将余下部分按 \(z^j y^K,\ a\le j\le b-K\) 展开，将每个系数向上取整，得到 \(Q\)。质量保持，改变量是若干个 \([0,1)\) 系数乘以
\[
 V_j=e_j L_K^{(j)}(t)/\binom{j+K}K=e_j\prod_{\ell=1}^K(1-t/r_\ell)
\]
之和。由 Laguerre 三项递推，根是对角 \(j+2i+1\ (0\le i<K)\)、副对角 \(\sqrt{i(j+i)}\ (1\le i<K)\) 的对称三对角矩阵的特征值。故
\[
 |r_\ell-j|\le 2K+2\sqrt{K(j+K)}\le0.022j .
\]
\(K\) 是偶数，只有在根区间内才可能有负贡献。在这个区间每个因子绝对值小于 \(0.05\)，所以 \(V_j\ge-0.05^K e_j\) 在全轴成立。于是
\[
 G\ge(\delta-e^{-0.001p}-p\,0.05^K)W>0 .
\]
其质量等于 \(\delta\)，且 \(\sum u_j=U(1)=B\)，即得结论。

## 最小次数与无理性

设 \(0<\delta=A-B\gamma<1\)，\(B\ne0\)，令 \(N_*(A,B)\) 为上述最小次数。则
\[
 1+N_*(A,B)\asymp 1+\log(|B|/\delta).
\]
上界见前。对下界，在[梅林变换](gamma_period_integer_log_gap_zh.md)中消去全部二阶极点并在每一个 \(-j-1\) 处取值，得到
\[
 |u_j|\le4(j+1)\delta
 \left(\binom{2j+1}j\binom{N+j+2}{N-j}\right)^2 .
\]
相加再用每个二项式至多为二的上指标次幂，即得下界。

定义 \(s_N\) 为次数至多 \(N\) 的此类正积分在 \(A,B\) 都为整数时的最小值。常数函数一可行，且上面的系数界保证积分不超过一时仅有有限对 \(A,B\)。若 \(\gamma=u/v\) 既约，则对充分大 \(N\) 有 \(s_N=1/v\)，由 Bézout 等式和正性构造得到。若 \(\gamma\) 无理，对连分数收敛分数取适当符号有 \(0<\delta<1/|B|\)。因此
\[
 \gamma\notin\mathbb Q
 \quad\Longleftrightarrow\quad
 \limsup_{N\to\infty}\frac{-\log s_N}{N}>0.
\]
此刻画仍需要独立构造小的正积分。

## 只用有理数选定全部系数

取 \(h=\lfloor p/2\rfloor\)。由上述对 \(E_h\) 的逐点上界，除以 \(e^{-h}e_h(h)\gg p^{-1/2}\)，得到
\[
 \gamma=H_h-\log h-\sum_{k=1}^L
 \frac{L_k^{(h)}(h)}{k\binom{h+k}k}+O(e^{-0.0016p}).
\]
令 \(\rho=(h-1)/(h+1)\)，用 \(2\sum_{i=0}^{p^2}\rho^{2i+1}/(2i+1)\) 替代 \(\log h\)，余项至多 \(2\rho^{2p^2+3}/(1-\rho^2)\)。记得到的有理数为 \(g\)。在 \(Q_0\) 中两处 \(\gamma\) 同时换成 \(g\)，其改变量为
\[
 (g-\gamma)\left(\sum u_j e_j-BW\right).
\]
它在系数多项式的前 \(K\) 项无贡献，且绝对值为 \(O(e^{-0.0011p})W\)，因为 \(e_j\le pW\)。所以取整之前的正性余量仍够用。如此给定 \(p,A,B\) 后，生成整数系数只需有理运算。对任意 \(\delta\) 这个算法都能运行，但保证严格正性仍需下界 \(\delta\ge e^{-10^{-5}p}\)。
