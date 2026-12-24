# 几乎全部整数点导数和中段余项仍不足以固定实常数

接续[零均值与分母](gamma_gregory_normalization_zh.md)。任意固定实数 r，都有次数至多 N 的有理多项式 \(\widetilde A_N=A_N+B_N\)，满足

- \(\int_0^1 B_N=0,\ N!B_N'\in\mathbb Z[x]\)。
- 在 \(h<m\le N\) 的全部整数处，\(\widetilde A_N'(m)=1/m\)，其中 \(h=o(N)\)。
- 对任意固定 \(0<\delta<1/2\)，在 \(\delta N\le m\le(1-\delta)N\) 上，\(r+\log m-\widetilde A_N(m)\) 与原余项 \(\gamma+\log m-A_N(m)\) 的比为 \(1+o(N^{-K})\)，任意固定 K 均可，且一致。
- 各固定素数处 \(B_N\) 的全部系数趋于零，且在 \(p>N\exp(-\sqrt{\log N})\) 处全部为 p 进整数。

## 构造与归一化

取 \(h=\lceil 4N/\sqrt{\log N}\rceil,\ l=\lfloor N/2\rfloor\)，只需考虑充分大的 N。令
\[
 P(x)=\prod_{j=h+1}^N(j-x),\quad
 F(x)=\int_0^xP(u)du-\int_0^1(1-u)P(u)du.
\]
则 \(F'=P,\ \int_0^1F=0\)。设 \(C=F(l)\)。有
\[
 P(0)/N^2\ll C\ll NP(0),\qquad P(0)=N!/h!.
\]
事实上，\(C=\int_0^1uP(u)du+\int_1^lP(u)du\)。第一项只看 \(0<u<1/N\) 即得所需正下界。从 1 到 \(h+1\) 的部分非负。其后每个区间 \([k,k+1]\) 用
\[
 |P(u)|\le(k-h)!(N-k)!\le (N-h)!
\]
控制，总量相对 \(P(0)\) 至多 \(N/\binom Nh=o(N^{-2})\)。

## 实端估计

取 \(B_N=tF/N!\)。让 t 为[上一文末段](gamma_gregory_normalization_zh.md)所给 U 的整数倍，使 \(tC/N!\) 最接近 \(r-\gamma\)。由
\[
 \log(UC/N!)\le 2N\sqrt{\log N}-\log(h!)+O(N)
 \le -(2+o(1))N\sqrt{\log N},
\]
中心误差比任意固定指数还小。F 的分母整除 \(\operatorname{lcm}(1,\ldots,N+1)\)，因此各局部要求成立。

从 l 到 m 的途经区间上，
\[
 \frac{|P(u)|}{P(0)}\le \binom Nk^{-1}\binom kh^{-1}.
\]
对沿途整数 k，\(\binom Nk\ge\binom Nm\)（允许端点相等），且 \(k\ge\delta N-O(1)\)。故
\[
 |B_N(m)-B_N(l)|\ll_r
 N^3\binom Nm^{-1}\exp(-h\log(\delta N/(2h))).
\]
由[统一余项公式](gamma_gregory_frequency_zh.md)即可得到所述任意多项式阶相对精度。这个构造牺牲了开头 h 个导数值，也未保持不同阶数的精确递推。

## 把例外移到随 N 增大的区间

把 P 改为
\[
 P(x)=\prod_{1\le j\le h\ \text{或}\ 2h<j\le N}(j-x).
\]
则每个固定正整数最终也满足导数等式。此时 \(P(0)=N!h!/(2h)!\)。仍用上面的 F 和 C。以下证明 \(C/P(0)\gg1/\log^2 N\)，同时核对实端误差。

在 \(0\le u\le1/(2\log N)\) 上 \(P(u)/P(0)\gg1\)，故第一项有足够的正下界。对 \(1\le k<h,\ k\le u\le k+1\)，首段因子归一化后绝对值至多 \(1/\binom hk\)，末段至多 \(((2h+1)/(N+1))^k\)，由指数上界得到。取 \(k\le h/2\) 时用 \(\binom hk\ge h\)，后半段直接用几何尾，合计 \(O(1/N)\)。

当 \(h\le u\le4h\) 时，首段至多 \((4e)^h\)。末段只取 \(4h<j\le N\) 便给出 \(((4h+1)/(N+1))^h\) 的上界，其它因子绝对值至多一。因此这段积分为 \(o(N^{-2})\) 倍的 \(P(0)\)。当 \(4h\le k\le u\le k+1\le N\) 时，从全体根的乘积除去缺失的 h 项得到
\[
 |P(u)|/P(0)\le \binom Nk^{-1}(2h/(k-2h))^h .
\]
在 \(4h\le k\le l\) 上总量也可忽略。故 C 有所需下界。在固定中段上最后的幂因子为 \(\exp(-h\log(N/h)+O_\delta(h))\)，归一化步长的对数仍至多为 \((-2+o(1))N\sqrt{\log N}\)。原结论全部成立，导数例外区间改为 \(h<m\le2h\)。

## 同时保留固定下标的任意阶实渐近

在上一段的 P 上再乘
\[
 \prod_{j=1}^w(j-x)^b,\qquad w=\lfloor N^{1/4}\rfloor,\quad b=\lceil\sqrt{\log N}\rceil .
\]
额外次数 \(wb=o(h)\)，所以仍有 \(\deg F\le N\)。额外常数因子的对数为 \(O(w\log^2 N)\)，不影响步长主估计。对 \(0\le u\le c/\log^2 N\) 取充分小的固定 c，全部因子归一化的乘积仍有正下界。

对任意固定整数 \(m\ge1\)，在 \(m\le u\le w/2\) 上，额外因子归一化后至多为 \(\binom wm^{-b}\)，由分区间阶乘估计即得。对 \(w/2\le u\le w\)，额外因子至多一，原首末两段乘积至多 \(((2h+1)/(N+1))^{w/2}\)。这里对非整数 w/2 直接用 u 代入指数界。对 \(w\le u\le h\)，令 \(k=\lfloor u\rfloor\)，额外代价至多为 \((eu/w)^{wb}\)。若 \(w\le u\le\sqrt N\)，原首段的对数上界为 \(-k\log(h/k)\le-(1/2-o(1))k\log N\)，而额外对数代价为 \(O(u\sqrt{\log N})\)。若 \(\sqrt N\le u\le h\)，末段的指数衰减足够，因为 \(w\log^{3/2}N=o(\sqrt N)\)。更远的区间直至 l 同理由上一段控制。

所以 \(C\gg P(0)/\log^4 N\)，且对每个固定的 m，
\[
 B_N(m)=r-\gamma+o(N^{-K})\qquad(\text{每个固定 }K>0).
\]
原中段论证中额外对数代价为 \(O(w\log^{3/2}N)\)，仍可吸收。由于补入了重根，每个固定正整数上的任意固定阶正阶导数也最终完全一致。
