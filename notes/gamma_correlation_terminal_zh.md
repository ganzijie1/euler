# 若分母有限，斐波那契检验在结束前有长段连续通过

沿用[检验定义](gamma_correlation_gap_zh.md)，取 \(q=F_n\)。不论 \(\gamma\) 的有理性如何，存在某个 \(N>140000000\)，使第 \(N\) 层开始连续 175000 层都通过。这个结论不指定 \(N\) 的上限。

若无理，由[间距证明](gamma_correlation_gap_zh.md)直接得到。以下设 \(\gamma=a/b\) 既约，令 \(B=\log_\phi b\)。由[分母证书](gamma_ten_million_bound_zh.md)及 \(\phi^{10}=55\phi+34<128\)，有 \(B\ge33219381/\log_2\phi>33219381\cdot10/7>47450000\)。

在 \(2.97B\le n\le3B\)，若一层未通过，则存在 \(1\le d\le q^{1/4}\) 且 \(\|dq^2\gamma\|\le2q^{-1/2}<1/b\)。故 \(b\mid d q^2\)，即
\[
 g_n=\gcd(b,F_n^2)\ge b/d\ge b^{1/4}.
\]
若有八个这样的下标 \(n_1<\dots<n_8\)，由斐波那契数的强整除性
\[
 \gcd(g_i',g_j')\le F_{\gcd(n_i,n_j)}^2\le\phi^{2(n_j-n_i)},\qquad g_i'=g_{n_i}.
\]
在每个素数处比较最大赋值、各赋值之和与各对最小值之和，有
\[
 b\ge{\rm lcm}(g_1',\ldots,g_8')
 \ge\frac{\prod_i g_i'}{\prod_{i<j}\gcd(g_i',g_j')}
 \ge b^{2-2\cdot16\cdot0.03}=b^{1.04}.
\]
因为每个相邻间隙在所有差值之和中出现 \(i(8-i)\le16\) 次。矛盾。

所以有至多七个未通过下标。连续通过的最长区间长度至少为 \((0.03 B-8)/8>175000\)，起点大于 \(140000000\)。这也说明长段检验通过与有理假设相容。

## 最后一次通过的位置

若 \(\gamma=a/b\)，那么最后一次通过的下标 \(n_*\) 满足
\[
 4B-22\sqrt B\le n_*<4B+3 .
\]
右端因为 \(n\ge4B+3\) 时 \(q=F_n\ge\phi^n/3>b^4\)，取 \(d=b\) 即失败。

证明左端时，以每个整除 \(b\) 的素数幂 \(p^e\) 为一项，赋予权重 \(\log_\phi p\)。这些权重之和为 \(B\)。令 \(r\) 为使 \(p^e\mid F_r^2\) 的最小正下标，若不存在就略去。由强整除性，满足条件的下标恰为 \(r\) 的倍数。对同一 \(r\) 的权重求和为 \(w_r\)，则 \(w_r\le\log_\phi(F_r^2)\le2r\)。因此
\[
 \sum_r w_r/r\le 2\lfloor\sqrt B\rfloor+B/\sqrt B\le3\sqrt B.
\]
对任意连续 \(M\) 个下标求和，有
\[
 \sum_n\log_\phi\gcd(b,F_n^2)\le B+3M\sqrt B.
\]
取 \([4B-22\sqrt B,4B-20\sqrt B]\) 内全部整数，\(M\ge\sqrt B\)。若全部失败，仍由 \(b\mid dF_n^2\) 得每项至少为 \(B-n/4\ge5\sqrt B\)，与平均至多 \(4\sqrt B\) 矛盾。
