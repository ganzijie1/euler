# 短区间调和和的既约分母与欧拉常数

取 \(N^2\le a<2N^2\) 的整数，记
\[
 D(a,N)=\operatorname{den}(H_{a+N}-H_a),\quad
 J(a,N)=\operatorname{lcm}(a+1,\ldots,a+N).
\]
以下证明给出平均公式，\(\mathbb E\) 表示在这些起点上的均匀平均。
\[
 \mathbb E\log D(a,N)=N(\log N+\log4+\gamma)+o(N).
\]
这是[固定端点比例公式](gamma_correlation_denominator_zh.md)的另一种极限，区间长度约为起点的平方根。

## 最小公倍数的精确分解

令 \(P=\prod_{j=1}^N(a+j),\ C_h=\lfloor(a+N)/h\rfloor-\lfloor a/h\rfloor\)。按素数幂统计重复因子得
\[
 \log J(a,N)=\log P-\sum_{h\le N}\Lambda(h)(C_h-1).
\]
因为 \(h>N\) 的倍数至多出现一次，而 \(h\le N\) 必出现。一个完整的 \(h\) 周期内 \(C_h\) 的均值为 \(N/h\)，偏离均值至多 1。故 \(\mathbb E C_h=N/h+O(h/N^2)\)，加权总误差为 \(O(1)\)。用素数定理和 \(\sum_{h\le N}\Lambda(h)/h=\log N-\gamma+o(1)\) 得
\[
 \mathbb E\log J=\mathbb E\log P-N\log N+(\gamma+1)N+o(N).
\]
这里带常数项的公式也可直接由
\(\log N!=N\sum_{h\le N}\Lambda(h)/h-\sum_{h\le N}\Lambda(h)\{N/h\}\)
推出，因最后一项除以 \(N\) 由素数定理趋于 \(\int_0^1\{1/t\}\,dt=1-\gamma\)。再用 \(\log P=N\log a+O(1)\) 及 \(\int_1^2\log t\,dt=\log4-1\)。

## 约分损失

有 \(0\le\mathbb E\log(J/D)\ll\sqrt N\log N\)。若某素数的最高幂在区间内只出现一次，则该素数处的分母达到最大赋值。因而 \(p>N\) 没有损失，\(p\le\sqrt N\) 的总损失由每个至多 \(\log(3N^2)\) 得到所需上界。

对于 \(\sqrt N<p\le N\)，若出现 \(p^2\) 的倍数则最高者唯一。否则损失最多为 \(\log p\)。设 \(v=\lfloor a/p\rfloor,\ r=C_p\)，则损失要求
\[
 \sum_{i=1}^r (v+i)^{-1}=0\pmod p.
\]
其中 \(r\) 只有两种可能且 \(r\le p\)。当 \(r=p\) 必含 \(p^2\) 的倍数，可略去。对 \(r<p\)，上式清分母是首项为 \(r\) 的 \(r-1\) 次多项式，根数至多 \(r-1\)。每个模 \(p^2\) 的周期内符合条件的起点至多 \(O(p(N/p+1))=O(N)\)。因 \(p^2\le N^2\)，概率为 \(O(N/p^2)\)。乘 \(\log p\) 后求和至多 \(O(\sqrt N\log N)\)。合并得结论。
