# 整数条件强迫的部分和限制

采用[二重极点部分和](gamma_double_prefix_zh.md)中的条件，额外要求 \(A\in\mathbb Z\)。令 \(Y(n)=\sum_{i<n}W_i\)，则 \(Y\) 递增（允许相等），\(Y(M)=MS\)。对任意固定 \(0<\epsilon<0.475\)，若 \(S\le M^{0.475-\epsilon}\)，则对 \(2\le R\le c_\epsilon\log M\)
\[
 Y(\lfloor M/R\rfloor)\ll_\epsilon MS\,\frac{\log(2R)}R.
\]
这里 \(R\) 可取整数。

## 素数处的同余

取奇素数 \(p>\sqrt M\)，置 \(r=\lfloor M/p\rfloor\)。有
\[
 \sum_{j=1}^r Y(jp)/j^2\equiv0\pmod p .
\]
事实上在 \(2p^2 A\) 中，一阶调和数与 \(1/n\) 型项均模 \(p\) 为零，因 \(p^2>M\)。来自 \(H_{n-1}^{(2)}\) 的项剩下 \(-\sum_{j\le r} j^{-2}\sum_{n>jp}n w_n\)。由零一次矩及分部求和，内和为 \(Y(jp)-jp W_{jp}\)，即得。

因此 \(Z(p)=p^{-1}\sum_{j\le r}Y(jp)/j^2\) 是分母整除 \(\operatorname{lcm}(1,\ldots,r)^2\) 的非负有理数。

## 下降只能发生在分段边界

按 [Baker–Harman–Pintz 的素数间隔界](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/BakerHarmanPintz.pdf)，相邻素数 \(p<q\le M\) 有 \(q-p\ll p^{0.525}\)。在 \(M/(2R)<p\le M\) 中，若 \(p,q\) 属于相同的 \(r\) 段，则
\[
 Z(p)-Z(q)\le (1-p/q)Z(p)\ll S R^2 M^{-0.475}.
\]
由 \(\log\operatorname{lcm}(1,\ldots,2R)=O(R)\)，取 \(c_\epsilon\) 充分小后，右侧小于该段的取值间距。故 \(Z(p)\le Z(q)\)。

相邻两段的交界，\(r\) 减为 \(r-1\)，分子至多损失 \(MS/r^2\)，于是 \(Z(p)-Z(q)\ll S/r\)。这里各段长度远大于素数间隔，故不会越段。末段 \(Z\le2S\)。反向相加得 \(Z(p)\ll S\log(2R)\)。在 \(M/R\) 右侧取最近素数，利用 \(Y(p)\le pZ(p)\)，即得结论。

## 增强的下界

设 \(R=\lfloor c_\epsilon\log M\rfloor\)。对 \(i\ge M/R\)，将其按 \(M/2^j\) 分组，上述部分和界给出
\[
 \sum_{M/R\le i<M} W_i\log(1+1/i)\ll S\log^2(2R)=o(S\log M).
\]
整数端点可在分组时并入更宽一段，或将 \(R\) 减半。故低下标部分仍须贡献至少一半对数和，而其总质量至多 \(O(SM\log R/R)\)。用五次幂的 Hölder 不等式及 \(F(i)-F(i+1)\gg\log^5(1+1/i)\)，得到
\[
 S\gamma-A\gg_\epsilon
 \frac{S\log^9 M}{M^4(\log\log M)^4}.
\]

## 去掉下界中的双对数损失

仍取 \(R\asymp c_\epsilon\log M\)。令 \(Y(x)=Y(\min(M,\lfloor x\rfloor))\)，在 \(x\ge M\) 延拓为常数 \(MS\)。置
\[
 T(x)=\frac1x\sum_{j\ge1}\frac{Y(jx)}{j^2},\qquad
 B=\sup_{x\ge M/R}\frac{Y(x)}x .
\]
在上述范围内的素数处 \(0\le T(p)-Z(p)\ll S\)，因尾和至多 \(MS/(pr)\)。对 \(M/R\le p\le M/2\)，取不超过 \(2p\) 的最大素数 \(q\)。由各分段上的单调性与越段降幅，\(Z(p)\le Z(q)+O(S)\)，因为这里只跨越比例有界的一段下标。又 \(qT(q)\le2pT(2p)\)，且 \(T(q)\ll S\log(2R)\)，故
\[
 T(p)-T(2p)\ll S.
\]
另一方面差值正是交错和。把偶数项与下一奇数项配对，并用 \(Y\) 递增，得
\[
 T(p)-T(2p)\ge \frac{Y(p)}p-
 B\sum_{j\ge1}\left(\frac1{2j}-\frac{2j}{(2j+1)^2}\right).
\]
级数等于 \(\pi^2/8-\log2<1\)。对任意 \(x\in[M/R,M/3]\) 向右取最近素数并用 \(p/x=1+o(1)\)，在其余区间直接用 \(Y(x)/x\le3S\)。取上确界后吸收 \(B\) 项，得 \(B\ll S\)。因此前面的低下标总质量上界可改成 \(O(SM/R)\)，最终有
\[
 S\gamma-A\gg_\epsilon S\log^9 M/M^4 .
\]

## 用平均结果扩大参数范围

上述去掉双对数的下界对任意固定 \(0<\epsilon<13/15\) 和 \(S\le M^{13/15-\epsilon}\) 仍成立。采用 [Guth–Maynard 的推论 1.4](https://arxiv.org/pdf/2405.20552#page=3)，不再需要单个素数间隔的幂次上界。

令 \(H=M^{2/15+\epsilon/3}\)。在 \([M/(4R),2M]\) 中，所有长度超过 \(2H\) 的相邻素数间隔的总长为 \(O_A(M/\log^A M)\)，任意固定 \(A\) 均可。每个这样的间隔有至少常数比例的整数起点产生长度 \(H\) 的无素数区间。按二倍区间应用上述推论即得，适当扩大端点区间也同样成立。

在长度不超过 \(2H\) 的相邻素数间隔上，若属于同一段，则 \(Z\) 降幅至多
\(O(SR^2 H/M)\)，仍小于取值间距。对更长间隔，用 \(Z(p)\ll SR\) 及 \(1-p/q\ll R(q-p)/M\) 估计，累加使 \(Z\) 下降的部分至多 \(O_A(SR^2/\log^A M)\)。跨段另计因去掉末项产生的 \(O(S/r)\)。该总长界也保证每个分段都有素数，且取最近素数的相对损失比任何固定对数负幂还小。故从 \(p\) 到 \(2p\) 的总下降仍为 \(O(S)\)，以上交错和与 Hölder 论证保持有效。
