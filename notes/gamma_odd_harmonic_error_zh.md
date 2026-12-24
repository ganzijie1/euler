# 二进同余判据的实误差门槛

沿用[奇数调和差分格](gamma_odd_harmonic_lattice_zh.md)。写
\(W(x)=\sum_{i=1}^N w_i x^i,\ S=W(1),\ A=\sum_i w_i G(i),\ Q=2^{b_m}\)。
假设对数消去，且 \(W(x)-S\) 被 \((1-x)^m\) 整除。有
\[
 A-S\gamma=\int_0^\infty W(e^{-t})K(t)\,dt,\qquad
 K(t)=\frac1t-\frac1{2\sinh(t/2)}>0.
\]
事实上对 \(n\ge1\)，\(\int_0^\infty e^{-nt}K(t)\,dt\) 的一阶差分为 \(1/(n+1/2)-\log(1+1/n)\)，两边在无穷远处的归一化由 \(G(n)-\log(4n)\to\gamma\) 给出。

若沿 \(m\to\infty\) 的一个子列满足
\[
 S\equiv1\pmod Q,\qquad A\in\mathbb Z,\qquad |A-S\gamma|\le1/2,
\]
则 \(\gamma\) 无理。因为 \(Q\mid A\)，若 \(\gamma=a/b\)，有界整数 \(aS-bA\equiv a\bmod Q\) 最终只能等于 \(a\)，与 \(\gamma>1/2\) 矛盾。

## 绝对积分的下界

对任意这样的多项式，令 \(\mathcal E=\int_0^\infty|W(e^{-t})|K(t)\,dt\)，则
\[
 \mathcal E\gg |S|(m/N)^4 .
\]
先看 \(x=e^{-t}\in[1/2,1]\)，相应权重 \(K(-\log x)/x\gg1-x\)，因为 \(K(t)\sim t/24\)。设 \(B=\sup_{[1/2,1]}|W|\)。Markov 一阶导数界给 \(\mathcal E\gg B/N^4\)，因为在取得最大值的一侧存在长度 \(1/(8N^2)\) 的区间使绝对值至少为 \(B/2\)。

若 \(B\ge m^4 |S|\)，结论成立。否则用高阶 Markov 界
\[
 \|W^{(m)}\|_\infty\le
 4^m B\,\frac{\prod_{j=0}^{m-1}(N^2-j^2)}{(2m-1)!!}.
\]
也可仅在端点 1 使用此界并逐项展开所有阶。由 Taylor 余项和 \((2m-1)!!m!=(2m)!/2^m\) 可知当 \(0\le1-x\le c(m/N)^2\) 时
\[
 |W(x)-S|\le B(2e^2 c)^m\le |S|/2
\]
只要绝对常数 \(c\) 充分小。积分即得下界。

判据中 \(S=1\) 时因 \(A\) 是 \(Q\) 的倍数而无法满足误差条件，所以 \(|S|\ge Q-1\)。因此若要求 \(\mathcal E\le1/2\)，必有
\[
 N\gg m Q^{1/4}.
\]
特别对于 \(N\le m^2\)，即使有[小高度解](gamma_odd_harmonic_height_sharp_zh.md)，仍需证明带符号积分的抵消。若 \(W\) 在区间上不变号，则这一范围的判据不可能成立。

## 低高度下的尺度

若 \(\|w\|_1\le e^{Cm}|S|\)，在 \(0\le t\le c_C m/N\) 上由指数函数在零处的 Taylor 余项得
\[
 |W(e^{-t})-S|\le \|w\|_1(Nt)^m/m!\le |S|/2.
\]
因此 \(\mathcal E\gg_C |S|m^2/N^2\)。对于 \(\mathcal E\le1/2\) 必须 \(N\gg_C m\sqrt{|S|}\)。

删除 \(A\) 的整性要求时，能在仅差多项式因子的尺度实现小绝对积分。令 \(d=\lceil 10m^2\log_2(m+1)\rceil\)。对 \(0,\ldots,d\) 的所有子集作前 \(m\) 个幂和（含零次）比较。向量数至多 \(\prod_{j=0}^{m-1}(1+(d+1)^{j+1})<2^{d+1}\) 对充分大的 \(m\) 成立。取有相同向量的两个不同子集，生成多项式相减，除以最低非零幂并调整符号，得到
\[
 1-\sum_{i=1}^d\mu_i x^i\equiv0\bmod (1-x)^m,\quad \mu_i\in\{0,1,-1\}.
\]
在下标乘法卷积下，令 \(L=2^r\)，取
\[
 w=S\delta_L*\big((r+4)\mu-\mu*\mu-(r+2)\delta_2*\mu\big).
\]
括号内质量为一，正次幂矩至 \(m-1\) 阶为零。对数矩为 \(-(r+2)\log 2\)，因为 \(\mu*\mu\) 的对数矩为 \(\mu\) 的两倍，故最终 \(\sum w_i\log(4i)=0\)。总变差至多 \(|S|((2r+6)d+d^2)\)。由 \(K(t)\ll t\) 和 \(\sum_i|\mu_i|/i^2\le\zeta(2)\)，
\[
 \mathcal E\ll\frac{|S|}{L^2}
 \left((r+4)\zeta(2)+\zeta(2)^2+(r+2)\zeta(2)/4\right).
\]
取 \(Q\le |S|\le Q^C\)，\(r=\lceil\log_2(\sqrt{|S|}\,m)\rceil\)，则 \(\mathcal E=O_C(1/m)\)，支撑为 \(O(\sqrt{|S|}\,m^5\log^2 m)\)。无条件有 \(A\in Q\mathbb Z_{(2)}\)，即分母为奇数且分子被 \(Q\) 整除。

例如 \(S=Q+1\) 时，要让 \(A\) 整数，必有 \(|(1+1/Q)\gamma-A/Q|=O(1/(mQ))\)，这与 \(A/Q\) 为整数矛盾。可见即使控制了绝对积分，也还需要选择适当的质量并消去分母。

## 稀疏伸缩的分母障碍

上述构造中，设 \(T\) 为最后一个非零下标，则 \(T=L(\max\{i:\mu_i\ne0\})^2\)，末项系数为 \(-S\)。对充分大的 \(m\)，有 \(3L<T\le Ld^2\)。在
\[
 2T-2L<p<2T
\]
中的每个素数只在最后一个非零下标处出现，且仅出现一次。于是 \(p\nmid S\) 时必有 \(v_p(A)=-1\)。

由 [Fiori、Kadiri 与 Swidinsky 的素数定理误差估计](https://arxiv.org/abs/2206.12557)，上述区间有 \((2+o(1))L/\log T\) 个素数。这里 \(\log T\asymp m\)，且 \(T/L\) 仅按多项式增长，所以素数定理两端点的误差均为 \(o(L/\log T)\)。因而
\[
 \log\operatorname{den}(A)\ge(2-o(1))L-\log |S|.
\]
这对全部 \(Q\le |S|\le Q^C\) 成立。更一般地，只要最后两个非零下标相隔至少 \(L\)，且 \(L<T/2\)、\(T/L\) 按 \(\log T\) 的固定次幂增长，同一论证会强制末项权重或分母至少一方指数增长。
