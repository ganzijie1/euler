# 一个截断值的二进部分与无理性判据

取 \(m=2N=2^{k+1}\)，使用[前文](gamma_bernoulli_trim_pair_zh.md)中的单个 \(U=U_{m,m}\)。记 \(\sigma=1+\log(2\pi)\)，\(L=\lfloor\sigma m/\log 2\rfloor\)。写 \(U=f/(D2^a)\) 为既约分数，\(D\) 奇，令
\[
 x=2^{-a}(fD^{-1}\bmod 2^a),\qquad
 Z=\min_{b\ge1} b_{\rm odd}\max\{b,2^L\|bx\|\},
 \qquad b_{\rm odd}=b/2^{v_2(b)} .
\]
这里 \(D^{-1}\) 取模逆。若 \(\gamma\) 有理，则
\[
 \log Z\ge(\log(2\pi)-1)m-o(m).
\]

**直接证明。** \(D(U-x)\) 为整数。令 \(j\) 为离 \(bx\) 最近的整数，\(V=b(U-x)+j\)，则 \(DV\) 为整数，且
\[
 |V-b(\gamma+\log m)|\le\|bx\|+b e^{-\sigma m+o(m)} .
\]
若 \(\gamma=u/v\)，考察整数对
\((q,c)=(Dv b\log_2 m,D(vV-u b))\)。由 \(\log D\le m+o(m)\)，
\[
 |q|\ |q\log 2-c|\ |qc|_2
 \le e^{(2-\sigma)m+o(m)} b_{\rm odd}\max\{b,2^L\|bx\|\}.
\]
若沿子列突破指数下界，则 \(b\le e^{O(m)}\)，且 \(c/q\to\log2\)，与[曲线周期子空间定理的二维应用](gamma_bernoulli_trim_pair_zh.md)矛盾。

**从修正项理解。** 在 \(U\) 旁加入 \(U\pm2^{-L}\) 和 \(U\pm2^{-a}\)。因 \(a>L\) 最终成立，给定质量 \(b\) 时能在 \(bU\) 上附加任意 \(2^{-a}\) 的整数倍，取其中使结果为奇分母且偏移量绝对值最小的，即得上文 \(V\)。因此这里不需要相邻 Bernoulli 分子的公因子估计。

**计算。** 固定 \(v_2(b)=s\) 时，可将 \(b=2^s t\) 中 \(t\) 为奇数的限制放宽至任意自然数，并以 \(t\) 替代 \(b_{\rm odd}\) 计费。因为每个放宽后的代价都至少为真实代价，而每个 \(b\) 在精确指数处取等，跨 \(s\) 取最小值保持不变。于是
\[
 Z=\min_{0\le s\le L}2^s\min_{t\ge1}t\max\{t,2^{L-s}\|2^stx\|\}.
\]
\(s>L\) 不会更优，取 \(b=1\) 即得。内层按[连分数算法](gamma_bernoulli_trim_window_zh.md)精确求解。

## 数值核对与计数

[精确程序](verify_gamma_bernoulli_single.py)对 \(3\le a\le9\) 的全部奇分子和 \(1\le L\le a\) 穷举比较。按 \(m=16,32,64,128,256,512\) 的顺序，实际截断的 \(\log Z/m\) 约为
\[
 2.403901,\quad 2.530913,\quad 2.712145,\quad
 2.748890,\quad 2.786369,\quad 2.814724 .
\]
若要应用上节判据，需无穷次低于 \(0.837877\ldots\) 一个固定正量。

在全体奇分子 \(x=j/2^a,\ 1\le j<2^a,\ a\ge L\) 中，满足 \(Z\le Y\) 的比例至多
\[
 O\big((L+1)^2Y2^{-L}\big),\qquad 1\le Y<2^L.
\]
固定 \(b=2^st,\ t\) 奇，须有 \(2^s t^2\le Y\)，且 \(\|2^s t x\|\le Y/(2^Lt)\)。因 \(2^s t x\bmod1\) 均匀遍历分母 \(2^{a-s}\) 的奇分子，所占比例至多 \(2Y/(2^Lt)+O(2^{s-a})\)。对 \(t,s\) 求和即得。故能给出充分条件的分子在这个总体中所占比例至多 \(e^{-(2+\epsilon)m+o(m)}\)。该计数没有给出确定的 Bernoulli 分子在总体中的分布。
