# 每个最高素数幂引出的差分限制

沿用[首项系数](gamma_cm_gregoryjetindex_zh.md)。给定素数 \(q\le N\)，令 \(Q=q^k\le N<q^{k+1}\)，\(d=\varphi(Q)\)。有
\[
 \boxed{q\mid g_{r,N}\qquad(r=Q-1+bd,\quad b=0,1,\ldots,\quad r<N).}
\]
例如 \(N=100,\ q=5\) 时 \(Q=25\)，对应 \(r=24,44,64,84\)。若某阶已经没有非零首项，按约定 \(g_{r,N}=0\)。

## 赋值函数的有限差分

令 \(f(a)=\sum_{l=1}^k{\bf1}_{q^l\mid a}\)，在所需范围等于 \(v_q(a)\)。取 \(u_i=\Delta^i f(1)\)，普通生成函数的二项变换给出
\[
 \sum_{i\ge0}u_i Z^i
 =\sum_{l=1}^k\frac{Z^{q^l-1}}{(1+Z)^{q^l}-Z^{q^l}} .
\]
对 \(P=q^l\)，分母为 \(1+R\)。每项 \([Z^j]R=\binom Pj,\ 1\le j<P\) 的赋值为 \(l-v_q(j)\)，至少 \(j/\varphi(P)\)，等号仅当 \(j=\varphi(P)\)。这是因为赋值为 1 时 j 为 \(P/q\) 的正倍数且至多 \(\varphi(P)\)，赋值至少为 2 时 \(j/\varphi(P)<2\)。逆级数展开故有
\[
 v_q([Z^h](1+R)^{-1})\ge\lceil h/\varphi(P)\rceil
\]
且当 h 为 \(\varphi(P)\) 的倍数时取等。对指定 r，最高幂对应的系数赋值恰为 b，其余至少为 \(b+1\)，所有 \(i>r\) 也至少为 \(b+1\)。由 Newton 展开，
\[
 0=\sum c_a v_q(a)=\sum_{i=r}^{N-1}u_i\sum_a c_a\binom{a-1}i .
\]
除以 \(q^b\) 后模 q 即得结论。

## 与分母跳跃的位置比较

当 \(N=p\) 为素数，\(\sqrt p<q<p\)，令 \(h=\lfloor(p-1)/q\rfloor\)。最大位置唯一为 \(hq\)，因为 \(p-1-hq\le q-2\) 且没有 \(q^2\) 倍数。因此在 \(1\le r\le hq\) 内，\(q\mid b_r\) 当且仅当 \(r\equiv h\bmod(q-1)\)，由[最高赋值规则](gamma_cm_gregoryhalf_zh.md)得知。更大的 r 也没有跳跃，因为剩余长度小于 \(q-1\)，且余下区间没有 q 的倍数。
故上述强制因子在这个范围只有 \(h=q-1\) 时与跳跃重合。等价地，
\[
 q(q-1)<p<q^2.
\]
至多一个 q 满足这个条件。这解释了 \(p=43,\ q=7\) 时全部 6 的正倍数行直到 42 都有共同因子。这里仅针对由最高素数幂强迫的因子，其他约束还可能造成额外因子。

## 这些强制位置的总数量

对 \(q\le\sqrt N\)，每个 q 至多占 \(1+N/\varphi(Q)\) 行。将 q 按 k 分组，\(q>N^{1/(k+1)}\)，故对 \(k\ge2\)，
\[
 \sum_{q} \frac{N\log q}{\varphi(q^k)}
 \ll N\log N\sum_{a>N^{1/(k+1)}}a^{-k}
 \ll N^{2/(k+1)}\log N.
\]
最后一式可用首项加积分得到，常数与 k 无关。于是对所有素数长度，这些与跳跃重合的强制位置各计一份 \(\log q\)，总和为 \(O(N^{2/3}\log^2 N)\)。这并未控制全部 \(g_{r,N}\) 的高度或所有额外因子。
