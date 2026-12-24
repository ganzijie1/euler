# Beta 平均后仍有阶乘级的公因子消去后分母

记 \(B_h\) 为[Beta 平均](gamma_ein_dworkbeta_zh.md)中 \(V_h\) 的最简分母，\(b=2^h\)。则
\[
 \liminf \frac{\log B_h}{b\log b}\ge 1/6 .
\]
取固定小 \(\epsilon>0\)，令 \(b^{2/3+\epsilon}\le p\le b^{1-\epsilon}\) 为素数，写 \(b=qp+r\)。只用 \(0<r<p/2\) 的素数。此时 \(2b<p^2\)，\((b)_b\) 恰有 q 个 p 因子，最后一个出现于乘到 \(2qp\) 时。对各个 \(1\le k\le b\)，分母 \(k(b)_k\) 的赋值最多为 \(q+1\)，且只有 \(k=qp\) 能达到。事实上 \(k\le(q-1)p\) 时 \(b+k-1<2qp\)，而 \(b+qp-1\ge2qp\)。又 \(\binom{b}{qp}\) 模 p 为 1。故只要
\[
 h-(h-1)2^q\not\equiv0\bmod p,
\]
就有 \(v_p(B_h)=q+1\)，因为 \(2^{qp}\equiv2^q\bmod p\)。

按[素数倒数相位](gamma_gregory_primephase_zh.md)的一次倒数情形，满足 \(r<p/2\) 的素数在每个完整二倍区间比例一致为 \(1/2+o(1)\)，部分区间同理。额外同余所损失的分母对数至多
\[
 \sum_{q\le b^{1/3-\epsilon}}(q+1)\log|h-(h-1)2^q|
 =o(b).
\]
这里 h 充分大时对所有 \(q\ge1\) 均为非零整数。故[逐段加总](gamma_gregory_threequarters_zh.md)得下界 \((1/6-\epsilon-o(1))b\log b\)，令 \(\epsilon\) 趋零即得。

[精确有理数计算](check_gamma_ein_dworkbeta.py)在 \(h=3,\ldots,12\) 求出最简分母，并用高精度浮点计算实误差。\(h=10,11,12\) 时，\(\log B_h/\log(b!)\) 为 \(1.2163,1.1957,1.1769\)，而 \(\log|V_h-\gamma|/b\) 约为 \(-0.6004,-0.5989,-0.5978\)。

